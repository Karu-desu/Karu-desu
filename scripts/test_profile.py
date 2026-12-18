"""Offline tests. The fixtures never get written into the profile."""
import json
import unittest
from datetime import date
from unittest.mock import patch
from xml.etree import ElementTree as ET

import stats
from profile_svg import ROOT, render, verify

DATA = json.loads((ROOT/'activity.json').read_text(encoding='utf-8'))


def response(private=False):
    values = DATA["series"]
    end = date.fromisoformat(DATA['end'])
    days = [dict(date=str(end-stats.DAY*(364-i)),contributionCount=n)
            for i,n in enumerate(values)]
    calendar = dict(totalContributions=sum(values),weeks=[dict(contributionDays=days)])
    repo = dict(name=stats.PROJECT,isPrivate=private,isFork=False,
                stargazerCount=3,forkCount=1,primaryLanguage=None,
                languages=dict(totalSize=200, edges=[dict(node={"name":"C++"},size=200)]))
    repos = dict(totalCount=1,nodes=[repo],pageInfo=dict(hasNextPage=False))
    user = dict(repositories=repos,contributionsCollection=dict(contributionCalendar=calendar))
    return {"data":{"user":user}}


class Test(unittest.TestCase):
    def test_streaks(self):
        self.assertEqual(stats.metrics([0]*365),(0,0,0,0))
        self.assertEqual(stats.metrics([0]*359+[2,1,1,0,1,1]),(6,5,2,3))
        self.assertEqual(stats.metrics([1]*365),(365,365,365,365))
        self.assertEqual(stats.metrics([0]*363+[3,0]),(3,1,0,1))
        with self.assertRaises(ValueError):
            stats.metrics([0]*364)

    def test_collect(self):
        with patch("stats.get",side_effect=[response(),{"total_count":17},{"total_count":4}]) as api:
            data=stats.collect()
        self.assertEqual(data["series"],DATA["series"])
        self.assertEqual(data["languages"],[("C++",100.0)])
        self.assertEqual((data["commits"],data["prs"],data["stars"]),(17,4,3))
        self.assertIn("privacy:PUBLIC",api.call_args_list[0].args[1]["query"])
        for call in api.call_args_list[1:]:
            self.assertIn('is%3Apublic',call.args[0])
        for mobile in (False,True):
            self.assertIn("C++",render(data,mobile))

    def test_private_data_rejected(self):
        with patch('stats.get',return_value=response(True)),self.assertRaises(ValueError):
            stats.collect()

    def test_incomplete_calendar(self):
        bad=response()
        cal=bad["data"]["user"]["contributionsCollection"]["contributionCalendar"]
        cal["totalContributions"]+=1
        with patch("stats.get",return_value=bad),self.assertRaises(ValueError):
            stats.collect()

    def test_project_split(self):
        for mobile in (False,True):
            main=render(DATA,mobile,'main')
            project=render(DATA,mobile,'project')
            self.assertNotIn('Loremember',main)
            self.assertIn('Loremember',project)
            self.assertNotIn('data:image',project)
            self.assertEqual(ET.fromstring(main).get('width'),ET.fromstring(project).get('width'))
            self.assertEqual(len(ET.fromstring(main).findall('.//{*}rect/{*}title')),365)

    def test_layouts(self):
        for small in (False,True):
            for example in (DATA,dict(DATA,series=[0]*365,project=None),
                            dict(DATA,series=[14]*365,languages=[("A&B",100)])):
                svg=render(example,small)
                verify(svg)
                self.assertEqual(ET.fromstring(svg).get("width"),"420" if small else "900")
                self.assertEqual(svg.count('data:image/jpeg;base64,'),1)
                self.assertEqual('Loremember' in svg,bool(example['project']))
                self.assertIn('prefers-reduced-motion:reduce',svg)
                for cls in ('rain','eyes','light','caret','sweep'):
                    self.assertIn(f'class="{cls}"',svg)
                    self.assertIn('.'+cls+'{animation:',svg)

if __name__=='__main__':
    unittest.main()
