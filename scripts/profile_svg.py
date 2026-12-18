"""Rebuild the responsive profile from the public snapshot or GitHub."""
import argparse
import base64
import json
from datetime import date
from html import escape
from pathlib import Path
from xml.etree import ElementTree as ET

from scenes import BLUE, CAT, CORAL, DEFS, GOLD, LILAC, LINE, MUTED, PAPER, PINK, icon, word
from stats import DAY, collect, metrics

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
MONO = "Consolas,'Liberation Mono',monospace"
SANS = "'Segoe UI',Arial,sans-serif"
TOOLS = [
    [('python','Python',''),('js','JavaScript',''),('code','HTML / CSS','')],
    [('react','React','Vite'),('node','Node.js','Express'),('db','SQL / Prisma','Postgres · SQLite')],
    [('git','Git','GitHub'),('crt','VS Code',''),('bot','Codex','Antigravity')],
    [('pen','Krita',''),('film','Pivot','Animator'),('game','Roblox','Studio')],
]
CATEGORIES = [('CODE',BLUE),('BUILD',GOLD),('DEV',LILAC),('CREATE',PINK)]


def render(data,small,part='full'):
    width,frame,margin,pad = (420,23,8,36) if small else (900,64,29,95)
    right = width-pad+frame-margin
    span = right-pad
    center = (right+pad)/2
    edge = width-margin
    end = date.fromisoformat(data['end'])
    series = data['series']
    total,active,current,best = metrics(series)
    buf=[]
    add=buf.append

    def rect(x,y,w,h,fill,stroke='none',extra=''):
        add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" stroke="{stroke}" {extra}/>')
    def path(d,stroke='none',fill='none',weight=1,extra=''):
        add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{weight:g}" {extra}/>')
    def line(x,y,x2,c=LINE):
        path(f'M{x:g} {y:g}H{x2:g}',c)
    def text(x,y,value,size=15,c=PAPER,anchor='start',weight=400,spacing=0,sans=False):
        add(f'<text x="{x:g}" y="{y:g}" fill="{c}" font-size="{size:g}" font-weight="{weight}" font-family="{SANS if sans else MONO}" text-anchor="{anchor}" letter-spacing="{spacing:g}">{escape(str(value))}</text>')
    def label(x,y,s,c=CORAL,anchor='start',size=None):
        text(x,y,s,size or (11 if small else 14),c,anchor,700,1 if not small else .4)
    def clipped(x,y,w,h,fill='#1c121b',stroke=LINE,cut=10):
        path(f'M{x:g} {y:g}h{w:g}v{h-cut:g}l{-cut} {cut}h{cut-w:g}Z',stroke,fill)
    def brackets(x,y,w,h,r):
        path(f'M{x} {y+r}v{-r}h{r}M{x+w-r} {y}h{r}v{r}M{x} {y+h-r}v{r}h{r}M{x+w-r} {y+h}h{r}v{-r}',BLUE,'none',2.3)
    def housing(y,h,project=False):
        rail=frame-margin-5
        cut=14 if small else 26
        path(f'M{margin} {y+8}l8-8H{frame-5}v{h}H{margin}Z','none','url(#rail)')
        rect(margin,y+9,rail,h-9,'url(#scan)')
        path(f'M{frame} {y}H{edge-cut}l{cut} {cut}V{y+h-13}l-13 13H{frame}Z','#b55256','url(#case)',1.4)
        if not small:
            tx,ty=margin+20,y+h-20
            add(f'<g transform="translate({tx} {ty}) rotate(-90)">')
            text(0,0,'LOREMEMBER' if project else 'KARU-DESU    /    GITHUB',13,'#461523','start',700,1.4)
            add('</g>')
        if not project:
            for pct in (.15,.47,.75):
                rect(margin+rail*.25,y+round(h*pct),rail*.5,2,'#541924')
        rect(frame+1,y+cut,edge-frame-2,h-cut-14,'url(#scan)',extra='opacity=".26"')

    # Only the illustrated skyline is raster. All interface art is inline SVG.
    banner=133 if small else 219
    header_img=base64.b64encode((ASSETS/'rooftop.jpg').read_bytes()).decode('ascii')
    add(f'<clipPath id="view"><rect width="{width}" height="{banner}"/></clipPath><g clip-path="url(#view)">')
    add(f'<image xlink:href="data:image/jpeg;base64,{header_img}" width="{width}" height="{width/3:.2f}" y="{-2 if small else -25}"/>')
    rect(0,0,width,banner,'url(#shade)')
    rect(0,banner-45,width,46,'url(#fade)')
    add('<g transform="skewX(-8)">')
    rect(0,-94,width+75,banner+94,'url(#rains)',extra='class="rain"')
    add('</g>')
    rect(0,0,width,banner,'url(#scan)')
    add('</g>')
    headx=18 if small else 44
    add(word('KARU-DESU',headx,36 if small else 63,22 if small else 39))
    hy=70 if small else 124
    line(headx,hy,headx+(172 if small else 344),'#f46d68')
    rect(headx,hy+11,23 if small else 40,9 if small else 13,CORAL)
    label(headx+(31 if small else 52),hy+(20 if small else 23),'GITHUB PROFILE',PAPER)
    sh=119 if small else 192
    sky=buf[:]
    buf.clear()
    add(word('PROFILE',pad,sh+(17 if small else 26),16 if small else 25))
    for k in range(3):
        path(f'M{right-34+k*11} {sh+(33 if small else 49)}l6-12h6l-6 12Z',fill=CORAL,extra='class="light"' if k==2 else '')
    y=sh+(46 if small else 67)
    line(pad,y,right)
    for i,(name,glyph) in enumerate([('ABOUT','home'),('TOOLS','crt'),('ACTIVITY','pulse'),('PROJECTS','folder')]):
        xx=pad+(i+.5)*span/4
        color=BLUE if i==0 else '#f08d82'
        add(icon(glyph,xx,y+(20 if small else 27),16 if small else 22,color))
        label(xx,y+(43 if small else 56),name,color,'middle')
    y+=55 if small else 74
    rect(pad,y-5,span,5,'url(#rule)')
    line(pad,y,right)
    rect(pad+span/8-(25 if small else 43),y-1,50 if small else 86,2.5,BLUE)
    y+=14 if small else 22
    h=186 if small else 204
    clipped(pad,y,span,h,'#20131c','#85444e')
    inset=10 if small else 15
    sz=88 if small else 151
    px,py=pad+inset,y+inset
    add(f'<g transform="translate({px} {py}) scale({sz/100})">{CAT}</g>')
    clipped(px,py+sz,sz,16 if small else 23,CORAL,'none',6)
    label(px+7,py+sz+(12 if small else 17),'KARU','#331522')
    start=px+sz+(12 if small else 25)
    col=(right-inset-start)/2
    for i,(key,value) in enumerate([('STUDIES','BSIT · Year 3'),('FOCUS','Web & Android'),
                                    ('OFFLINE','Art & games'),('EXPLORING','AI & Roblox')]):
        xx=start+(i%2)*col
        yy=py+(12 if small else 16)+(i//2)*(50 if small else 59)
        label(xx,yy,key,'#ed897f',size=10 if small else 13)
        text(xx,yy+(18 if small else 25),value,12.5 if small else 18,PAPER,weight=500,sans=True)
        line(xx,yy+(29 if small else 36),xx+col-8,'#57313e')
    x0=px if small else start
    for i,s in enumerate(['hey, i’m karu. i make small apps and','animate in my spare time.'] if small else
                         ['hey, i’m karu. i make small apps and animate','in my spare time.']):
        text(x0,y+(140 if small else 151)+i*(22 if small else 25),s,14 if small else 17,'#efd1c8')
    buf[-1]=buf[-1].replace('</text>',f'<tspan class="caret" fill="{BLUE}"> ▮</tspan></text>')
    y+=h+(24 if small else 32)
    add(word('TOOLS',pad,y,17 if small else 22))
    label(pad+(96 if small else 128),y+(15 if small else 20),'[12]',BLUE)
    label(right,y+(15 if small else 20),'WORKSPACE',MUTED,'end')
    y+=32 if small else 43
    columns=3 if small else 4
    gap=6 if small else 11
    tw=(span-(columns-1)*gap)/columns
    th=99 if small else 116
    for cat,tools in enumerate(TOOLS):
        tag,color=CATEGORIES[cat]
        for j,(glyph,top,sub) in enumerate(tools):
            row,column=(cat,j) if small else (j,cat)
            xx=round(pad+column*(tw+gap),2)
            yy=y+row*(th+gap)
            cx=xx+tw/2
            rect(xx,yy,tw,th,'#221620','#613745')
            rect(xx,yy,tw,th,color,extra='opacity=".034"')
            rect(xx,yy,tw,th,'url(#hatch)')
            rect(xx+5,yy+6,tw-10,th-12,'url(#bloom)')
            if cat==0 and j==0:
                brackets(xx-2,yy-2,tw+4,th+4,10 if small else 15)
            label(xx+8,yy+(14 if small else 18),tag,color,size=9.5 if small else 11.5)
            add(icon(glyph,cx,yy+(39 if small else 48),29 if small else 35,color))
            text(cx,yy+(69 if small else 84)+(0 if sub else 8),top,13 if small else 17,PAPER,'middle',600,sans=True)
            if sub:
                text(cx,yy+(86 if small else 103),sub,11.3 if small else 14,'#ddafb0','middle',sans=True)
    y+=(th+gap)*(4 if small else 3)-gap+(28 if small else 37)
    add(word('ACTIVITY',pad,y,16 if small else 22))
    label(right,y+(15 if small else 20),end.strftime('365 DAYS  /  %d %b %Y').upper(),MUTED,'end',10 if small else 13)
    y+=31 if small else 43
    line(pad,y,right)
    for i,(value,key) in enumerate([(total,'CONTRIBUTIONS'),(active,'ACTIVE DAYS'),(current,'STREAK NOW'),(best,'BEST STREAK')]):
        xx=pad+(i+.5)*span/4
        text(xx,y+(29 if small else 40),value,22 if small else 29,BLUE if i==0 else PAPER,'middle',700)
        label(xx,y+(48 if small else 64),key,MUTED,'middle',9.4 if small else 12.5)
        if i>0:
            path(f'M{pad+i*span/4} {y+15}v{33 if small else 49}',LINE)
    y+=66 if small else 88
    line(pad,y,right)
    y+=23 if small else 29
    step=span/53
    start_day=end-DAY*364
    sunday=start_day-(start_day.weekday()+1)%7*DAY
    tones=['#3c2431','#764050','#c05258','#ff866f',BLUE]
    last=-12
    for i,n in enumerate(series):
        day=start_day+i*DAY
        week,row=divmod((day-sunday).days,7)
        if day.day==1 and week-last>=(7 if small else 3) and week<51:
            text(pad+week*step,y,day.strftime('%b'),11 if small else 13,MUTED)
            last=week
        col=tones[0 if not n else 1 if n==1 else 2 if n<=3 else 3 if n<=6 else 4]
        add(f'<rect x="{pad+week*step:.2f}" y="{y+9+row*step:.2f}" width="{step*.8:.2f}" height="{step*.8:.2f}" fill="{col}"><title>{day} · {n}</title></rect>')
    y+=round(step*7)+(28 if small else 34)
    label(pad,y,'LAST 30 DAYS',CORAL)
    text(right-97,y,'Less',11 if small else 13,MUTED,'end')
    for i,c in enumerate(tones):rect(right-90+i*12,y-9,9,9,c)
    text(right,y,'More',11 if small else 13,MUTED,'end')
    y+=62 if small else 84
    recent=series[-30:]
    peak=max(1,max(recent))
    pts=[(pad+i*span/29,y-n*(43 if small else 61)/peak) for i,n in enumerate(recent)]
    plot='M'+'L'.join(f'{a:.2f} {b:.2f}' for a,b in pts)
    path(plot+f'V{y}H{pad}Z',fill=BLUE,extra='opacity=".08"')
    path(plot,BLUE,'none',1.6)
    for i,(a,b) in enumerate(pts):
        if recent[i]:add(f'<circle cx="{a:.2f}" cy="{b:.2f}" r="2.5" fill="{CORAL if recent[i]==peak else BLUE}"/>')
    for x,align,s in [(pad,'start',(end-29*DAY).strftime('%b %d')),(center,'middle',f'{sum(recent)} contributions'),(right,'end',end.strftime('%b %d'))]:
        text(x,y+20,s,11 if small else 13,MUTED,align)
    y+=39 if small else 46
    line(pad,y,right)
    for i,(key,value) in enumerate([('INDEXED COMMITS',data['commits']),('PULL REQUESTS',data['prs']),('PUBLIC REPOS',data['repos']),('STARS EARNED',data['stars'])]):
        xx=pad+(i%2)*(span/2+9) if small else pad+i*(span+16)/4
        yy=y+(23+i//2*25 if small else 29)
        label(xx,yy,key,MUTED,size=10.5 if small else 12.5)
        text(xx+(span/2-12 if small else span/4-18),yy,value,14 if small else 17,BLUE,'end',700)
    y+=49 if small else 31
    if data['languages']:
        for lang,pct in data['languages'][:3]:
            y+=25
            text(pad,y,lang,14,PAPER)
            text(right,y,f'{pct:g}%',14,BLUE,'end')
        y+=21
        text(pad,y,'By size in original public repositories',12,MUTED)
    y+=23 if small else 30
    front=buf[:]
    buf.clear()
    housing(sh,y-sh)
    front=sky+buf[:]+front
    buf.clear()
    # Separate image makes just the project area a usable GitHub link.
    footer_h=193 if small else 200
    housing(10,footer_h-25,True)
    add(word('PROJECTS',pad,28 if small else 33,16 if small else 22))
    p=data['project']
    if p is None:
        text(pad,91,'No featured public release.',15,MUTED)
    else:
        label(right,43 if small else 52,'ANDROID',MUTED,'end')
        line(pad,56 if small else 70,right)
        add(icon('book',pad+(13 if small else 23),83 if small else 114,24 if small else 42,PINK))
        tx=pad+(36 if small else 62)
        text(tx,89 if small else 105,'Loremember',19 if small else 23,PAPER,weight=700,sans=True)
        if small:
            text(pad,119,'An offline art commission tracker',14,PAPER,sans=True)
            text(pad,138,'I made for a friend.',14,PAPER,sans=True)
        else:
            text(tx,133,'An offline art commission tracker I made for a friend.',17,PAPER,sans=True)
        facts=[f'{p["stars"]} stars',f'{p["forks"]} forks']
        if p.get('language'): facts.insert(0,p["language"])
        text(pad if small else tx,161,'   /   '.join(facts),12 if small else 14,MUTED)
        bx=right-(78 if small else 119)
        by=69 if small else 96
        clipped(bx,by,right-bx,28 if small else 41,BLUE,'none',7)
        label(bx+(10 if small else 19),by+(19 if small else 26),'OPEN','#122330',size=14 if small else 18)
        ax=right-(22 if small else 32)
        ay=by+(19 if small else 26)
        path(f'M{ax} {ay}l10-10m-9 0h9v9','#122330','none',2)
    if part=='main':
        content=front
        height=y
    elif part=='project':
        content=buf
        height=footer_h
    else:
        content=front+[f'<g transform="translate(0 {y})">']+buf+['</g>']
        height=y+footer_h
    desc=(f'Karu-desu, IT student. {total} contributions on {active} days in 365 days to {end}. '
          f'Current streak {current} days. Best streak {best} days.') if part!='project' else 'Open Loremember for Android.'
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="name desc">\n'
         f'<title id="name">Karu-desu</title><desc id="desc">{desc}</desc>'+DEFS+
         f'<rect width="{width}" height="{height}" fill="#1a101b"/>\n'+'\n'.join(content)+'\n</svg>\n')
    verify(svg)
    return svg


def verify(svg):
    root=ET.fromstring(svg)
    if '<image ' in svg and len(root.findall('.//{*}rect/{*}title'))!=365:
        raise ValueError('Calendar incomplete')
    if any(s in svg for s in ('<script','<foreignObject','href="http')) or 'prefers-reduced-motion' not in svg:
        raise ValueError('Invalid media')
    if len(svg.encode())>1_000_000:
        raise ValueError('Image exceeds size budget')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--live',action='store_true')
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    snapshot=ROOT/'activity.json'
    data=collect() if args.live else json.loads(snapshot.read_text(encoding='utf-8'))
    files={snapshot:json.dumps(data,separators=(',',':'))+'\n'}
    for mobile,name in ((False,'profile'),(True,'mobile')):
        files[ASSETS/(name+'.svg')]=render(data,mobile,'main')
        files[ASSETS/(name+'-project.svg')]=render(data,mobile,'project')
    for dest,source in files.items():
        if args.verify:
            if dest.read_text(encoding='utf8')!=source:
                raise ValueError(f'{dest.name} is stale')
        else:
            dest.write_text(source,encoding='utf8',newline='\n')
    print('Verified' if args.verify else 'Rendered',data['end'],metrics(data['series']))


if __name__=='__main__':
    main()
