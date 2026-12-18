"""Public GitHub data only. Never query private repositories or user details."""
import json
import os
from collections import Counter
from datetime import date, timedelta
from urllib.request import Request, urlopen

USER = "Karu-desu"
PROJECT = "Loremember-Releases"
DAY = timedelta(days=1)
QUERY = """
query PublicProfile($cursor:String) {
  user(login:"Karu-desu") {
    repositories(first:50,after:$cursor,privacy:PUBLIC,ownerAffiliations:[OWNER]) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        name isFork isPrivate stargazerCount forkCount
        primaryLanguage { name }
        languages(first:20,orderBy:{field:SIZE,direction:DESC}) {
          totalSize
          edges { size node { name } }
        }
      }
    }
    contributionsCollection {
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
    }
  }
}
"""


def get(path, payload=None):
    headers = {"User-Agent": "karu-public-profile", "Accept": "application/vnd.github+json",
               "Authorization": "Bearer " + os.environ["GITHUB_TOKEN"]}
    body = json.dumps(payload).encode() if payload else None
    if body:
        headers["Content-Type"] = "application/json"
    with urlopen(Request("https://api.github.com/"+path, data=body, headers=headers), timeout=30) as response:
        result = json.load(response)
    if result.get("errors") or result.get("incomplete_results"):
        raise ValueError("Incomplete GitHub response")
    return result


def collect():
    repos = []
    cursor = None
    while True:
        user = get("graphql", {"query":QUERY,"variables":{"cursor":cursor}})["data"]["user"]
        page = user["repositories"]
        repos.extend(page["nodes"])
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]
    if len(repos) != page["totalCount"] or any(r["isPrivate"] for r in repos):
        raise ValueError("Expected complete public repository data")
    calendar = user["contributionsCollection"]["contributionCalendar"]
    counts = {date.fromisoformat(d["date"]): d["contributionCount"]
              for week in calendar["weeks"] for d in week["contributionDays"]}
    if sum(counts.values()) != calendar["totalContributions"]:
        raise ValueError("Inconsistent contribution totals")
    end = max(counts)
    series = [counts[end-i*DAY] for i in reversed(range(365))]
    langs = Counter()
    total_bytes = 0
    project = None
    for r in repos:
        if r["name"] == PROJECT:
            project = {"stars":r["stargazerCount"],"forks":r["forkCount"],
                       "language":(r["primaryLanguage"] or {}).get("name")}
        if r["isFork"] or r["name"].lower() == USER.lower():
            continue
        total_bytes += r["languages"]["totalSize"]
        for edge in r["languages"]["edges"]:
            langs[edge["node"]["name"]] += edge["size"]
    distribution = []
    if total_bytes:
        distribution = [(name,round(100*n/total_bytes,1)) for name,n in langs.most_common(3)]
    return dict(end=str(end),series=series,repos=len(repos),
                stars=sum(r["stargazerCount"] for r in repos if not r["isFork"]),
                commits=get("search/commits?q=author%3AKaru-desu+is%3Apublic&per_page=1")["total_count"],
                prs=get("search/issues?q=is%3Apr+author%3AKaru-desu+is%3Apublic&per_page=1")["total_count"],
                languages=distribution,project=project)


def metrics(series):
    if len(series) != 365 or any(type(v) is not int or v < 0 for v in series):
        raise ValueError("Expected 365 daily counts")
    longest = current = 0
    for count in series:
        current = current+1 if count else 0
        longest = max(longest,current)
    return sum(series),sum(bool(v) for v in series),current,longest
