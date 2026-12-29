import math,json
from schirm import bild,blatt
FPS=12;l=[]
def zu(t,w): # Lidschlag um Zeitpunkt w
    d=abs(t-w);return max(.08,min(1,d/.09)) if d<.09 else 1
def weich(a,b,u): u=max(0,min(1,u));u=u*u*(3-2*u);return a+(b-a)*u
BL,GE,GR,AUS="#2ba4f5","#ffc107","#4caf50","#12406b"
for i in range(int(8*FPS)):
    t=i/FPS;k=dict(licht=AUS,auf=zu(t,.25)*zu(t,2.9)*zu(t,4.6)*zu(t,6.9))
    if t<1.5: k["wink"]=1 if int(t*4)%2==0 else 2
    elif t<3.5: k.update(licht=BL,schein=.55+.4*math.sin((t-1.5)*5),by=weich(0,4,(t-1.5)*3))
    elif t<5: k.update(licht=GE,schein=.75,mund="gerade",by=weich(4,-14,(t-3.5)*4),bx=weich(0,14,(t-3.5)*4)-weich(0,28,(t-4.2)*4))
    elif t<7.2: k.update(licht=GR,schein=.75,offen=abs(math.sin((t-5)*7.3))*.75+.25)
    l.append(bild(**k))
blatt(l,"f");json.dump(len(l),open("anzahl.json","w"));print(len(l))
