import bpy,json,pathlib,hashlib,shutil,sys
from szene import bau
s,_,_=bau("schirm/f000.png",1600,1000,400);s.render.filepath=str(pathlib.Path("aufhaenger.png").resolve())
bpy.data.images[0].filepath=str(pathlib.Path("schirm/probe000.png").resolve());bpy.data.images[0].reload();bpy.ops.render.render(write_still=True);print("BILD FERTIG",flush=True)
s,tx,_=bau("schirm/f000.png",960,600,64);s.cycles.seed=3;s.render.use_persistent_data=True;alt={}
for i in range(json.load(open("anzahl.json"))):
    q=pathlib.Path(f"schirm/f{i:03d}.png");h=hashlib.md5(q.read_bytes()).hexdigest();z=pathlib.Path(f"video/{i:03d}.png").resolve()
    if h in alt: shutil.copy(alt[h],z);continue
    tx.image.filepath=str(q.resolve());tx.image.reload();s.render.filepath=str(z);bpy.ops.render.render(write_still=True);alt[h]=z
print("VIDEO FERTIG",len(alt))
