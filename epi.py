import json,os,random,math,urllib.request,sys,datetime
random.seed(77)
demo='--demo' in sys.argv
user=os.getenv('GITHUB_REPOSITORY_OWNER','longint1024')
if demo:
    days={ (7,4):1,(7,5):1,(37,6):1,(52,5):3 }
    today=datetime.date(2027,1,1)
else:
    query='query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}'
    req=urllib.request.Request('https://api.github.com/graphql',json.dumps(dict(query=query,variables=dict(login=user))).encode(),{'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
    data=json.load(urllib.request.urlopen(req,timeout=30))
    weeks=data['data']['user']['contributionsCollection']['contributionCalendar']['weeks'][-53:]
    dates={datetime.date.fromisoformat(d['date']):d['contributionCount'] for w in weeks for d in w['contributionDays']}
    today=max(dates)
    days={}
    for date,n in dates.items():
        k=364+(today.weekday()+1)%7-(today-date).days
        if k>=0:days[divmod(k,7)]=n
W=1140;H=480
out=[];a=out.append
a(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<title>EPI Night Shift — {sum(days.values())} contributions. Tower height represents daily activity.</title>
<defs>
<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#060e21"/><stop offset=".49" stop-color="#183765"/><stop offset=".73" stop-color="#081426"/><stop offset="1" stop-color="#060f20"/></linearGradient>
<linearGradient id="city" x2="1" y2="0"><stop stop-color="#27e7d2"/><stop offset=".5" stop-color="#67afff"/><stop offset="1" stop-color="#ca83ff"/></linearGradient>
<radialGradient id="glow"><stop stop-color="#5dffe5" stop-opacity=".75"/><stop offset="1" stop-color="#16edff" stop-opacity="0"/></radialGradient>
<pattern id="windows" width="7" height="8" patternUnits="userSpaceOnUse"><rect width="2" height="3" fill="#82b7ff" opacity=".26"/></pattern>
</defs><rect width="1140" height="480" rx="18" fill="url(#sky)"/>''')
def path(d,c,w=1,extra=''):a(f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" {extra}/>')
def label(x,y,s,col='#9cb8d5',size=13,extra=''):a(f'<text x="{x}" y="{y}" fill="{col}" font-family="monospace" font-size="{size}" {extra}>{s}</text>')
for i in range(210):
 x=random.randrange(1140);y=random.randrange(65,215)
 a(f'<circle cx="{x}" cy="{y}" r="{random.choice([.5,.8,1])}" fill="#95cfff" opacity=".{random.randrange(2,9)}"/>')
for i in range(20):
 path(f'M0 {170+i*2} Q300 {55+i*6} 580 {151+i*2} T1140 {97+i*4}','url(#city)',.8,'opacity=".09"')
a('<circle cx="865" cy="114" r="68" fill="url(#glow)" opacity=".32"/><circle cx="865" cy="114" r="27" fill="#bdfcff"/><circle cx="855" cy="105" r="26" fill="#112746"/>')
for j in range(2):
 for x in range(0,1140,13):
  h=random.randrange(10,76-j*15);y=200+j*22-h;w=random.randrange(9,32)
  a(f'<rect x="{x}" y="{y}" width="{w}" height="95" fill="{["#132847","#0b1b32"][j]}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#windows)" opacity=".5"/>')
a('<path d="M0 222H1140V350H0Z" fill="#09182d"/>')
label(36,43,'EPI  /  NIGHT SHIFT','#edfbff',25,'font-weight="bold" letter-spacing="2"')
label(38,68,'SINGLE-SHOT   ·   53 × 7   /   CONTRIBUTION MAP','#75eadf',12)
label(1100,41,f'{sum(days.values()):03} CONTRIBUTIONS','#e0efff',18,'text-anchor="end"')
label(1100,65,('DEMO   /   ' if demo else '')+today.isoformat(),'#93accc',12,'text-anchor="end"')
def pos(i,j):return (152+17*i-16*j,196+i+11*j)
def P(i,j):return '%d,%d'%pos(i,j)
for j in range(7):
 for i in range(53):
  x,y=pos(i,j);n=days.get((i,j),0)
  h=5 if not n else int(27+105*math.log1p(n)/math.log1p(max(3,max(days.values()))))
  c=['#50ffe1','#67caff','#bd8fff','#ffaf78'][min(3,n-1)] if n else ['#234665','#1e395b','#193457'][random.randrange(3)]
  a(f'<g transform="translate({x} {y})"><path d="M-15 0v{-h}l15 6v{h}Z" fill="{c if n else "#12233c"}"/><path d="M0 6v{-h}l15 -5v{h}Z" fill="{c if n else "#08182d"}"/><path d="M0 6v{-h}l15 -5v{h}Z" opacity=".55"/>')
  if n:
   for k in range(3,h,6):path(f'M-14 {-k}l14 6 14 -5','#0d2344',3)
   a(f'<circle cy="{-h}" r="42" fill="url(#glow)" opacity=".52"/>')
   path(f'M0 {-h}v-18',c)
   a(f'<circle cy="{-h-18}" r="2" fill="white"><animate attributeName="opacity" values="1;.2;1" dur="1.5s" repeatCount="indefinite"/></circle>')
  a(f'<path d="M-15 {-h}l15 -5 15 6 -15 5Z" fill="{c}" stroke="{"white" if n else "#336087"}" stroke-width=".7"/></g>')
pts=[P(i if j%2==0 else 52-i,j) for j in range(7) for i in ([0,52] if j<6 else [0,52,52])]
dist=[0]
for u1,u2 in zip(pts,pts[1:]):dist.append(dist[-1]+math.dist(list(map(int,u1.split(","))),list(map(int,u2.split(",")))))
keys=";".join(str(round(v/dist[-1],8)) for v in dist)
route='M'+' L'.join(pts)
times=';'.join(str(round((j*8+k)/56,7)) for j in range(7) for k in [0,7])+';1'
path(route,'#65e4ff',1.2,'opacity=".32"')
for b in range(24,-1,-1):
 a(f'<g><animateMotion path="{route}" calcMode="linear" keyPoints="{keys}" keyTimes="{times}" dur="11.2s" begin="{-11.2+b*.013:.3f}s" repeatCount="indefinite"/>')
 if b==0:a('<circle r="38" fill="url(#glow)"/><circle r="5" fill="white"/>')
 else:a(f'<circle r="{3-b*.08:.2f}" fill="#65ffed" opacity="{1-b/26:.2f}"/>')
 a('</g>')
for j in range(7):
 x=119+j*140
 label(x+48,359,'0'+str(j+1),'#6585a7',11)
 path(f'M{x} 365v98','#20344f')
for lab,y,c in [('Gx',384,'#64eedd'),('Gy',416,'#af95ff'),('ADC',452,'#ffbc81')]:
 label(40,y+4,lab,c,15)
 path(f'M119 {y}h980','#243950')
 for j in range(7):
  x=119+j*140
  if lab=='Gx':
   v=11 if j%2 else -11
   path(f'M{x} {y}l6 {v}h110l6 {-v}h18',c,2)
  elif lab=='Gy':path(f'M{x} {y}h122l5 -12h8l5 12' if j<6 else f'M{x} {y}h140',c,2)
  else:path(f'M{x} {y}h6v-12h110v12h24',c,1.6)
a('<g><animateTransform attributeName="transform" type="translate" from="119 0" to="1099 0" dur="11.2s" repeatCount="indefinite"/><path d="M0 342v123" stroke="white" opacity=".85"/><path d="M-5 340h10l-5 7Z" fill="white"/></g></svg>')
open('epi.svg','w').write(''.join(out))
