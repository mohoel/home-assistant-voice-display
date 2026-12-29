import bpy,sys,math,random,pathlib
from mathutils import Vector,Matrix
STL=str(pathlib.Path(__file__).resolve().parents[3]/"stl/lumi-enclosure.stl")
def srgb(h): 
    h=h.lstrip("#");c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
def mat(n,farbe,rau=.5,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=srgb(farbe);b.inputs["Roughness"].default_value=rau
    for a,v in k.items(): b.inputs[a.replace("_"," ")].default_value=v
    return m,b
def kiste(n,ort,gr,m,r=.01,rot=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=ort,rotation=(0,0,rot));o=bpy.context.object;o.name=n;o.scale=gr;bpy.ops.object.transform_apply(location=False,rotation=False);b=o.modifiers.new("b","BEVEL");b.width=r;b.segments=4;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def dreh(n,prof,ort,m,seg=96):
    v,f=[],[]
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,z in prof: v.append((r*math.cos(a),r*math.sin(a),z))
    k=len(prof)
    for i in range(seg):
        for j in range(k-1): f.append((i*k+j,((i+1)%seg)*k+j,((i+1)%seg)*k+j+1,i*k+j+1))
    e=bpy.data.meshes.new(n);e.from_pydata(v,[],f);o=bpy.data.objects.new(n,e);bpy.context.collection.objects.link(o);o.location=ort;e.materials.append(m)
    for p in e.polygons:p.use_smooth=True
    return o
def bau(schirm,breite=1600,hoehe=1000,proben=256):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine="CYCLES"
    p=bpy.context.preferences.addons["cycles"].preferences;p.compute_device_type="METAL";p.get_devices()
    for d in p.devices:d.use=d.type=="METAL"
    s.cycles.device="GPU";s.cycles.samples=proben;s.cycles.use_denoising=True;s.cycles.denoiser="OPENIMAGEDENOISE";s.render.resolution_x=breite;s.render.resolution_y=hoehe
    s.view_settings.view_transform="AgX";s.view_settings.look="AgX - Medium High Contrast";s.view_settings.exposure=.55;s.render.image_settings.file_format="PNG"
    w=bpy.data.worlds.new("w");s.world=w;w.use_nodes=True;w.node_tree.nodes["Background"].inputs[0].default_value=srgb("#c9d6e6");w.node_tree.nodes["Background"].inputs[1].default_value=.22
    # --- Holz
    holz,b=mat("holz","#a9794f",.42);n=holz.node_tree;t=n.nodes.new("ShaderNodeTexCoord");mp=n.nodes.new("ShaderNodeMapping");mp.inputs["Scale"].default_value=(.35,5,5)
    no=n.nodes.new("ShaderNodeTexNoise");no.inputs["Scale"].default_value=3;no.inputs["Detail"].default_value=9;no.inputs["Distortion"].default_value=.6
    fein=n.nodes.new("ShaderNodeTexNoise");fein.inputs["Scale"].default_value=30;fein.inputs["Detail"].default_value=6
    cr=n.nodes.new("ShaderNodeValToRGB");e=cr.color_ramp.elements;e[0].position=.3;e[0].color=srgb("#7d5230");e[1].position=.72;e[1].color=srgb("#c39464")
    mx=n.nodes.new("ShaderNodeMix");mx.data_type="FLOAT";mx.inputs[0].default_value=.25;bu=n.nodes.new("ShaderNodeBump");bu.inputs["Strength"].default_value=.12;bu.inputs["Distance"].default_value=.01
    l=n.links.new;l(t.outputs["Object"],mp.inputs[0]);l(mp.outputs[0],no.inputs["Vector"]);l(mp.outputs[0],fein.inputs["Vector"]);l(no.outputs[0],mx.inputs[2]);l(fein.outputs[0],mx.inputs[3]);l(mx.outputs[0],cr.inputs[0]);l(cr.outputs[0],b.inputs["Base Color"]);l(fein.outputs[0],bu.inputs["Height"]);l(bu.outputs[0],b.inputs["Normal"])
    kiste("board",(0,.35,-.06),(9,2.3,.12),holz,.02)
    # --- Wand
    wand,b=mat("wand","#b9b3a5",.95);n=wand.node_tree;no=n.nodes.new("ShaderNodeTexNoise");no.inputs["Scale"].default_value=45;no.inputs["Detail"].default_value=5;bu=n.nodes.new("ShaderNodeBump");bu.inputs["Strength"].default_value=.1;bu.inputs["Distance"].default_value=.01;n.links.new(no.outputs[0],bu.inputs["Height"]);n.links.new(bu.outputs[0],b.inputs["Normal"])
    kiste("wand",(0,1.56,2),(14,.1,8),wand,.001)
    # --- Lumi: Druck liegt mit der Rueckwand auf dem Bett -> aufrichten
    bpy.ops.wm.stl_import(filepath=STL);g=bpy.context.object;me=g.data
    vs=[v.co for v in me.vertices];mn=Vector([min(v[i] for v in vs) for i in range(3)]);mz=Vector([max(v[i] for v in vs) for i in range(3)]);c=(mn+mz)/2
    for v in me.vertices:
        q=v.co-c;x,y,z=q.y,-q.x,q.z;v.co=Vector((x*.01,-z*.01,y*.01+.5003))
    me.update();druck,b=mat("druck","#e9e4da",.55);n=druck.node_tree;t=n.nodes.new("ShaderNodeTexCoord");wv=n.nodes.new("ShaderNodeTexWave");wv.bands_direction="Y";wv.inputs["Scale"].default_value=.314/.02*10/3.14159*.32;bu=n.nodes.new("ShaderNodeBump");bu.inputs["Strength"].default_value=.10;bu.inputs["Distance"].default_value=.002;n.links.new(t.outputs["Object"],wv.inputs["Vector"]);n.links.new(wv.outputs[1],bu.inputs["Height"]);n.links.new(bu.outputs[0],b.inputs["Normal"]);b.inputs["Subsurface Weight"].default_value=.06;b.inputs["Subsurface Scale"].default_value=.02
    me.materials.clear();me.materials.append(druck);bpy.ops.object.shade_auto_smooth(angle=.5)
    lumi=bpy.data.objects.new("lumi",None);bpy.context.collection.objects.link(lumi);g.parent=lumi
    # --- Glas mit Bild, in der geneigten Front
    nn=Vector((0,-.98482,.17358));auf=Vector((0,.17358,.98482));mitte=nn*(.10244-.006)+auf*.2039+Vector((0,0,.5003))
    def scheibe(name,r,off,m):
        v=[mitte+nn*off]+[mitte+nn*off+(Vector((1,0,0))*math.cos(a)+auf*math.sin(a))*r for a in[2*math.pi*i/160 for i in range(160)]]
        e=bpy.data.meshes.new(name);e.from_pydata(v,[],[(0,i+1,(i+1)%160+1) for i in range(160)]);uv=e.uv_layers.new()
        for lo in e.loops:
            d=e.vertices[lo.vertex_index].co-v[0];uv.data[lo.index].uv=(.5+d.x/r/2,.5+d.dot(auf)/r/2)
        o=bpy.data.objects.new(name,e);bpy.context.collection.objects.link(o);e.materials.append(m);o.parent=lumi;return o
    glas,b=mat("glas","#050505",.05);b.inputs["Specular IOR Level"].default_value=.3;scheibe("glas",.2555,0,glas)
    oled=bpy.data.materials.new("oled");oled.use_nodes=True;n=oled.node_tree;b=n.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=(.002,.002,.002,1);b.inputs["Roughness"].default_value=.06
    tx=n.nodes.new("ShaderNodeTexImage");tx.image=bpy.data.images.load(str(pathlib.Path(schirm).resolve()));tx.extension="CLIP";n.links.new(tx.outputs[0],b.inputs["Emission Color"]);b.inputs["Emission Strength"].default_value=.85;b.inputs["Specular IOR Level"].default_value=.22;scheibe("oled",.2223,.0006,oled)
    lumi.rotation_euler=(0,0,math.radians(17));lumi.location=(-.12,-.15,0)
    # --- USB-Kabel hinten heraus
    kab,_=mat("kabel","#efefec",.5);cu=bpy.data.curves.new("k","CURVE");cu.dimensions="3D";cu.bevel_depth=.018;sp=cu.splines.new("BEZIER");P=[(-.33,.12,.05),(-.05,.5,.02),(.9,.72,.02),(2.6,.95,.02)];sp.bezier_points.add(len(P)-1)
    for q,c0 in zip(sp.bezier_points,P): q.co=c0;q.handle_left_type=q.handle_right_type="AUTO"
    cu.materials.append(kab);bpy.context.collection.objects.link(bpy.data.objects.new("k",cu))
    # --- Tasse
    ker,b=mat("keramik","#3f5f73",.32);b.inputs["Coat Weight"].default_value=.35
    dreh("tasse",[(0,.0),(.24,0),(.27,.02),(.285,.08),(.3,.6),(.305,.625),(.295,.635),(.283,.62),(.268,.1),(.24,.05),(0,.045)],(.93,.28,0),ker)
    kaf,_=mat("kaffee","#2a1408",.08);dreh("kaffee",[(0,.53),(.283,.53)],(.93,.28,0),kaf)
    bpy.ops.mesh.primitive_torus_add(location=(1.24,.16,.33),rotation=(math.pi/2,0,-.35),major_radius=.16,minor_radius=.035,major_segments=64,minor_segments=24);h=bpy.context.object;h.data.materials.append(ker);bpy.ops.object.shade_smooth()
    # --- Buecher
    pap,_=mat("papier","#ece3cf",.9);z=0
    for i,(f,br,ti,di,ro) in enumerate((("#c56a45",1.45,1.0,.17,.06),("#e8dcc3",1.3,.95,.13,-.05),("#35564a",1.2,.88,.2,.1))):
        m,_=mat(f"b{i}",f,.65);x,y=-1.5,.72
        kiste(f"p{i}",(x,y+.01,z+di/2),(br-.05,ti-.04,di-.035),pap,.004,ro);kiste(f"u{i}",(x,y,z+.012),(br,ti,.022),m,.008,ro);kiste(f"o{i}",(x,y,z+di-.012),(br,ti,.022),m,.008,ro)
        o=kiste(f"r{i}",(0,0,0),(br,.024,di),m,.01,ro);o.location=(x+math.sin(ro)*ti/2,y-math.cos(ro)*ti/2,z+di/2);z+=di
    # --- Pflanze auf den Buechern
    top,_=mat("topf","#d9cbb8",.75);dreh("topf",[(0,0),(.2,0),(.225,.02),(.27,.36),(.275,.4),(.255,.4),(.245,.34),(0,.33)],(-1.42,.7,z),top);erde,_=mat("erde","#2b1d13",1);dreh("erde",[(0,.345),(.247,.345)],(-1.42,.7,z),erde)
    bl,b=mat("blatt","#3d6b41",.4);b.inputs["Subsurface Weight"].default_value=.12;b.inputs["Subsurface Scale"].default_value=.05;random.seed(4)
    for i in range(26):
        a=i*2.39996+random.uniform(-.2,.2);la=random.uniform(.55,1.05);st=random.uniform(.35,1.15);v,f=[],[];N=16;M=6
        for j in range(N+1):
            u=j/N;b0=.105*math.sin(math.pi*min(1,u*.93+.07))**.8*(.35+.65*min(1,u*3))
            r=la*(u*math.cos(math.pi/2-st*.55)+.38*st*u*u);h=la*(u*math.sin(math.pi/2-st*.55)-.42*st*u*u)
            for k in range(M+1):
                q=(k/M-.5)*2;v.append((r*math.cos(a)-q*b0*math.sin(a),r*math.sin(a)+q*b0*math.cos(a),h+abs(q)*b0*.35))
        for j in range(N):
            for k in range(M): f.append((j*(M+1)+k,j*(M+1)+k+1,(j+1)*(M+1)+k+1,(j+1)*(M+1)+k))
        e=bpy.data.meshes.new("bl");e.from_pydata(v,[],f);e.materials.append(bl);o=bpy.data.objects.new("bl",e);bpy.context.collection.objects.link(o);o.location=(-1.42,.7,z+.34)
        for q in e.polygons:q.use_smooth=True
    # --- Licht: Fenster links, warme Lampe rechts hinten
    def licht(ort,ziel,gr,e,f,gy=None):
        L=bpy.data.lights.new("l","AREA");L.shape="RECTANGLE";L.size=gr;L.size_y=gy or gr;L.energy=e;L.color=srgb(f)[:3];o=bpy.data.objects.new("l",L);bpy.context.collection.objects.link(o);o.location=ort;o.rotation_euler=(Vector(ziel)-Vector(ort)).to_track_quat("-Z","Y").to_euler();return o
    licht((-4.6,-2.4,3.6),(0,.2,.3),2.2,95,"#fff0dc",2.8);licht((3.4,.7,2.2),(1.2,1.4,.8),.6,26,"#ffb469");licht((1.2,-4.5,3.4),(0,0,.3),2.5,26,"#dfe9ff")
    S=bpy.data.lights.new("sonne","SUN");S.energy=6;S.angle=math.radians(1.6);S.color=srgb("#ffd9a8")[:3];o=bpy.data.objects.new("sonne",S);bpy.context.collection.objects.link(o);ri=Vector((.74,.52,-.42)).normalized();o.rotation_euler=ri.to_track_quat("-Z","Y").to_euler()
    rahmen,_=mat("rahmen","#ffffff",1);F=Vector((-.05,.35,.62))-ri*5;qx=ri.cross(Vector((0,0,1))).normalized();qz=qx.cross(ri).normalized()
    def brett(u,v,bu,bv):
        o=kiste("fr",(0,0,0),(1,1,1),rahmen,.0001);o.matrix_world=Matrix.Translation(F+qx*u+qz*v)@Matrix((qx,qz,ri)).transposed().to_4x4()@Matrix.Diagonal((bu,bv,.03,1));o.visible_camera=False;o.visible_glossy=False
    for u in(-.8,.42): brett(u,0,.07,3)
    for v in(-.42,): brett(0,v,3,.07)
    brett(-3.75,0,6,8);brett(3.75,0,6,8);brett(0,4.7,8,8);brett(0,-5,8,8)
    # --- Kamera
    k=bpy.data.cameras.new("k");k.lens=75;k.sensor_width=36;k.dof.use_dof=True;k.dof.aperture_fstop=.36;ko=bpy.data.objects.new("k",k);bpy.context.collection.objects.link(ko);s.camera=ko
    ko.location=(.5,-5.4,1.28);ziel=Vector((-.10,0,.60));ko.rotation_euler=(ziel-ko.location).to_track_quat("-Z","Y").to_euler();bpy.context.view_layer.update();fp=lumi.matrix_world@mitte;k.dof.focus_distance=-(ko.matrix_world.inverted()@fp).z
    return s,tx,ko
if __name__=="__main__":
    a=sys.argv[1:];s,_,_=bau(a[0],int(a[2]),int(a[3]),int(a[4]));s.render.filepath=str(pathlib.Path(a[1]).resolve());bpy.ops.render.render(write_still=True)
