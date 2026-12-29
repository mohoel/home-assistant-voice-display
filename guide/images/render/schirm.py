"""Schreibt die Bildschirminhalte (Lumi als Figur) als PNG-Folge ueber Chrome."""
import re,sys,json,subprocess,pathlib
FW=pathlib.Path(__file__).resolve().parents[3]/"firmware/images";Z=pathlib.Path("schirm")
def teil(n,b,x,y):
    s=(FW/n).read_text();vb=[float(q) for q in re.search(r'viewBox="([^"]+)"',s)[1].split()];m=b/vb[2];h=vb[3]*m
    i=re.sub(r"^.*?<svg[^>]*>|</svg>\s*$","",s,flags=re.S);k=n.split(".")[0].replace("-","");i=re.sub(r'id="(\w+)"',rf'id="{k}\1"',i);i=re.sub(r'url\(#(\w+)\)',rf'url(#{k}\1)',i)
    return f'<g transform="translate({x-b/2-vb[0]*m:.2f} {y-h/2-vb[1]*m:.2f}) scale({m:.4f})">{i}</g>'
KOERPER=teil("lumi-wach.svg",462,0,-14);W1=teil("lumi-winkt-1.svg",112,182,0);W2=teil("lumi-winkt-2.svg",112,182,0)
def bild(auf=1,bx=0,by=0,licht="#12406b",schein=0,mund="lach",offen=0,wink=0):
    A="#7fd6ff";h=max(8,78*auf);s=KOERPER+(W1 if wink==1 else W2 if wink==2 else "")
    if schein: s+=f'<circle cy="-204" r="62" fill="url(#g{licht[1:]})" opacity="{schein}"/>'
    s+=f'<circle cy="-204" r="25" fill="{licht}"/><circle cx="-8" cy="-212" r="8" fill="#fff" opacity=".67"/>'
    for v in(-1,1): s+=f'<rect x="{v*56-22.5+bx}" y="{-25-h/2+by}" width="45" height="{h}" rx="{min(22,h/2)}" fill="{A}"/>'
    if offen: s+=f'<rect x="{-34+bx}" y="{52-offen*17}" width="68" height="{max(14,offen*34)}" rx="{max(7,offen*17)}" fill="{A}"/>'
    elif mund=="gerade": s+=f'<rect x="{-28+bx}" y="{44+by}" width="56" height="16" rx="8" fill="{A}"/>'
    else: s+=f'<path d="M{-34+bx} {44+by}Q{bx} {72+by} {34+bx} {44+by}" fill="none" stroke="{A}" stroke-width="17" stroke-linecap="round"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-233 -233 466 466" width="240" height="240"><defs><radialGradient id="g{licht[1:]}"><stop stop-color="{licht}" stop-opacity=".9"/><stop offset="1" stop-color="{licht}" stop-opacity="0"/></radialGradient></defs><rect x="-233" y="-233" width="466" height="466" fill="#000"/>{s}</svg>'
def blatt(l,name,px=720):
    """viele Bilder in einem Rutsch: ein hohes Blatt, danach zerschnitten"""
    from PIL import Image
    for a in range(0,len(l),16):
        t=l[a:a+16];p=Z/"_b.html";p.write_text('<body style="margin:0;background:#000;line-height:0">'+"".join(x.replace('width="240" height="240"',f'width="{px}" height="{px}" style="display:inline-block"') for x in t))
        subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--disable-gpu","--hide-scrollbars","--user-data-dir=../chrome",f"--window-size={px*4},{px*4}",f"--screenshot={Z/'_b.png'}",p.resolve().as_uri()],stdout=-3,stderr=-3)
        im=Image.open(Z/"_b.png").convert("RGB")
        for i in range(len(t)): im.crop((i%4*px,i//4*px,(i%4+1)*px,(i//4+1)*px)).save(Z/f"{name}{a+i:03d}.png")
if __name__=="__main__": blatt([bild(wink=1,licht="#2ba4f5",schein=.8),bild(),bild(licht="#ffc107",schein=.8,by=-12,bx=10,mund="gerade"),bild(licht="#4caf50",schein=.8,offen=1)],"probe")
