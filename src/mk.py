import json,os,io,base64
from PIL import Image,ImageDraw
exec(open('ex.py').read()); exec(open('ex2.py').read())
src=os.environ.get('EXDB','free-exercise-db')
d={e['id']:e for e in json.load(open(src+'/dist/exercises.json'))}
import re
def family(i,m):
    R=[('wrist','Wrist|Finger'),('shrug','Shrug'),('upright','Upright'),('rear','Rear|Reverse_Machine_Flyes|Face_Pull|Cable_Seated_Lateral'),
    ('calf','Calf'),('legcurl','Leg_Curl'),('legext','Leg_Extension'),('lunge','Lunge|Split_Squat|Step_Up'),('legpress','Leg_Press'),('squat','Squat'),
    ('kick','Kickback' if m=='glutes' else '$^'),('hinge','Deadlift|Pull_Through'),('bridge','Bridge'),('adduct','Adductor|Abductor'),
    ('abs','Crunch|Plank|Leg_Raise|Twist|Dead_Bug|Chop|Pallof|Hip_Raise'),
    ('hammer','Hammer_Curl'),('curl','Curl'),
    ('pushdown','Pushdown(?!.*Straight)' if m=='triceps' else '$^'),('extension','Extension'),('tpress','Close-Grip.*Press|Dip'),('pushdown','Pushdown' if m=='triceps' else '$^'),
    ('pullover','Straight-Arm'),('pulldown','Pulldown|Pullup|Chin-Up'),('row','Row|Barbell_Deadlift'),
    ('fly','Fly|Butterfly|Crossover'),('lateral','Lateral|Deltoid_Raise'),('front','Front.*Raise'),('press','Press|Pushups')]
    for k,r in R:
        if re.search(r,i):return k
    print('NOFAM',i);return i
rows=[(l.split('|')[:3]+[A.get(l.split('|')[0],'')]+l.split('|')[3:],False) for l in D.strip().split('\n')]
rows+=[(l.split('|'),True) for l in N.strip().split('\n')]
out=[];new=[];seen=set()
for (i,m,q,a,n,t),isnew in rows:
    if i not in d or i in seen: print('BAD',i);continue
    seen.add(i); im=[]
    fam=family(i,m)
    for p in d[i]['images'][:2]:
        x=Image.open(src+'/exercises/'+p).convert('RGB');x.thumbnail((480,480))
        b=io.BytesIO();x.save(b,'JPEG',quality=62,optimize=True)
        im.append('data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode())
    e=dict(id=i,m=m,q=q,a=a,f=fam,n=n,t=t.replace('Паузa','Пауза').split(';'),i=im);out.append(e)
    if isnew:new.append(e)
json.dump(out,open('data.json','w'),ensure_ascii=False)
print(len(out),len(new),os.path.getsize('data.json'))
