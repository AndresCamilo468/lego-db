import bpy,math,sys,json,os,time
from mathutils import Vector as V,Matrix
import glob
FP_=next(iter(glob.glob('/usr/share/fonts/**/LiberationSansNarrow-Bold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/*Condensed-Bold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/LiberationSans-Bold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)))
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'render','out');os.makedirs(OUT,exist_ok=True)
data=json.load(open(os.path.join(ROOT,'data','sets.json'),encoding='utf-8'))
# [año, número, ..., autos en la posición 6]
SETS=[[str(s['anio']),s['numero'],'','','','',';'.join(f"{c['tipo']},{c['color']},{c['acento']}" for c in s['render'])] for s in data if s.get('render')]
# forma específica por set: (forma, opciones) por auto
O={}
def o(ids,*c):
    for i in ids.split(): O[i]=c
o('77280','super wing0 scoop'),o('77264','open D','suv spare'),o('77263','sedan wing1'),o('77262','muscle blower wing2 flare'),o('77261','lmp hi'),o('77260','jdm wing2 side')
o('77257','super wing1'),o('77256','wedge louvre'),o('77255','muscle wing1 side'),o('77254','super wing1 S'),o('77253','super wing2 fin'),o('77237','muscle D scoop')
o('77238','super scoop','super wing2 S'),o('77239','round wing2 side'),o('77240','super wing1 low'),o('77241','jdm side wing2'),o('76920','muscle D'),o('76921','hatch wing2 side')
o('76922','sedan wing2 side','lmp side'),o('76923','super fin'),o('76924','suv spare','open'),o('76925','','super light wing1'),o('76934','wedge wing3 louvre'),o('76935','muscle wing1 side')
o('76914','super S'),o('76915','super scoop'),o('76916','lmp S'),o('76917','jdm side wing2'),o('76918','lmp','super scoop'),o('30657','lmp S'),o('76906','lmp S'),o('76907','super fin'),o('76908','wedge wing1')
o('76909','','super wing1'),o('76910','super wing2 side','lmp'),o('76911','classic'),o('76912','muscle blower'),o('30434','lmp'),o('76900','super wing2 S'),o('76901','jdm wing1 D'),o('76902','open S'),o('30343','open S')
o('76903','super wing2 side','classic D'),o('76904','drag','muscle D'),o('76905','super S','suv spare side'),o('76895','super'),o('76896','jdm wing2 side'),o('76897','hatch wing2 side'),o('76898','','suv side low')
o('76899','super wing2 side','suv side'),o('30342','super wing2 side'),o('75890','wedge wing3 louvre'),o('75891','muscle wing2 S'),o('75892','super wing2 side'),o('75893','muscle D scoop','muscle blower'),o('75894','hatch S lamps','suv lamps spare')
o('75895','round wing1 side'),o('75884','classic D'),o('75885','hatch wing2 side'),o('75886','super wing2 S'),o('75887','lmp'),o('75888','round wing2 side','round wing1'),o('75889','classic S','lmp S')
o('75877','muscle wing2 side'),o('75878','super low'),o('75880','super'),o('75881','super wing2 D','lmp D'),o('75882','super wing1 S fin'),o('75883','','super wing1'),o('75870','muscle wing1'),o('75871','muscle D')
o('75872','lmp S'),o('75873','super wing2 side'),o('75874','muscle wing1 D','muscle blower D'),o('75875','truck S','hotrod'),o('75876','lmp','lmp S'),o('75899','super'),o('75908','super wing2 S'),o('75909','super wing1'),o('75910','super wing1 S'),o('75912','round wing2 side','round wing2 side')
def lin(h):
    h=h.lstrip('#'); h=''.join(c*2 for c in h) if len(h)==3 else h
    f=lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
    return tuple(f(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
ABS={'#d3121f':'#d00a0a','#f4f4f4':'#f2f2ee','#2a2a2c':'#101013','#2f3033':'#1b1c20','#1f56b3':'#0050c8','#1c2f6e':'#0b1f66','#16264f':'#0a1a4c','#16327f':'#0a2a9c','#2348c9':'#1238d6','#1650c4':'#0a4fe0','#2d6fd6':'#0f7bea','#3f9fe0':'#1aa3f0','#5cb6ec':'#38baf5','#4fb3e6':'#25b1f0','#7cc3e8':'#6cc8f2','#f3d21b':'#ffcd00','#f3d21b':'#ffcd00','#e8b90c':'#ffc400','#f3b21b':'#ffae00','#ff7d0a':'#ff6d00','#f07a14':'#ff6a00','#c9d62a':'#b9de00','#c7e02c':'#c4ee00','#0b6150':'#00594a','#1f6b43':'#00702f','#1f5a3a':'#00502c','#3d8b45':'#0a9a3a','#39c938':'#16d322','#7fbf3a':'#6cc81a','#5b7a52':'#4f7a44','#7a3fa0':'#6f1fa8','#ef6fa8':'#ff4f9e','#ff8cc2':'#ff70b8','#00a99a':'#00b8a6','#3fb7d8':'#12bfe6','#b9c0c4':'#a9b0b6','#a9adb0':'#949a9f','#555':'#4a4d50','#e5301c':'#ee2408','#d8ac4a':'#d79a1e'}
mats={}
def mat(k,rough=.16,metal=0,emit=0):
    key=(k,rough,metal,emit)
    if key not in mats:
        m=bpy.data.materials.new(str(key));m.use_nodes=True;b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
        b.inputs['Base Color'].default_value=lin(k);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=.35 if not metal else 0;b.inputs['Coat Roughness'].default_value=.06
        if emit:b.inputs['Emission Color'].default_value=lin(k);b.inputs['Emission Strength'].default_value=emit
        mats[key]=m
    return mats[key]
BLK='#0d0d10'
def glass():return mat('#10161c',.03)
OFF=[0,0]
cuts=[]
def obj(verts,faces,m,bev=.06,smooth=False,cut=False):
    me=bpy.data.meshes.new('m');me.from_pydata([(x+OFF[0],y+OFF[1],z) for x,y,z in verts],[],faces);me.validate();me.update()
    ob=bpy.data.objects.new('o',me);bpy.context.collection.objects.link(ob);me.materials.append(m if not isinstance(m,str) else mat(m))
    import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    if bev:
        d=ob.modifiers.new('b','BEVEL');d.width=bev;d.segments=2;d.limit_method='ANGLE';d.angle_limit=.6
    if cut:
        for c in cuts:
            d=ob.modifiers.new('c','BOOLEAN');d.object=c;d.operation='DIFFERENCE'
    if smooth:
        for p in me.polygons:p.use_smooth=len(p.vertices)==4
    return ob
F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
def hexa(x0,x1,ya,yb,z0,zt,m,**k): # ya=(y0,y1)@x0, yb@x1; z0=(a,b); zt=((x0y0,x0y1),(x1y0,x1y1))
    g=.022
    v=[(x0+g,ya[0]+g,z0[0]),(x0+g,ya[0]+g,zt[0][0]),(x0+g,ya[1]-g,z0[0]),(x0+g,ya[1]-g,zt[0][1]),(x1-g,yb[0]+g,z0[1]),(x1-g,yb[0]+g,zt[1][0]),(x1-g,yb[1]-g,z0[1]),(x1-g,yb[1]-g,zt[1][1])]
    return obj(v,F,m,**k)
def box(x0,x1,y0,y1,z0,z1,m,**k):return hexa(x0,x1,(y0,y1),(y0,y1),(z0,z0),((z1,z1),(z1,z1)),m,**k)
def sym(f,y0,y1):f(y0,y1);f(-y1,-y0)
def cyl(c,ax,r,l,m,n=40,bev=.03):
    v=[];
    for s in(-l/2,l/2):
        for i in range(n):
            a=2*math.pi*i/n;p,q=r*math.cos(a),r*math.sin(a)
            v.append({'z':(c[0]+p,c[1]+q,c[2]+s),'y':(c[0]+p,c[1]+s,c[2]+q),'x':(c[0]+s,c[1]+p,c[2]+q)}[ax])
    f=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    return obj(v,f,m,bev=bev,smooth=True)
def bar(p,q,w,m,h=None):
    p,q=V(p),V(q);d=(q-p).normalized();s=d.cross(V((0,0,1)));s=s.normalized() if s.length>.01 else V((0,1,0));u=s.cross(d);h=h or w;v=[]
    for e in(p,q):
        for a in(-1,1):
            for b in(-1,1):v.append(tuple(e+s*a*w/2+u*b*h/2))
    return obj(v,F,m,bev=.03)
def stud(x,y,z,m):cyl((x,y,z+.1),'z',.3,.2,m,28,.03)
def studs(x0,x1,y0,y1,z,m,base=True): # placa con studs
    if base:box(x0,x1,y0,y1,z-.4,z,m)
    for i in range(round(x1-x0)):
        for j in range(round(y1-y0)):stud(x0+.5+i,y0+.5+j,z,m)
def wheel(x,y,r,w,rim='#c9ccd0'):
    s=1 if y>0 else -1
    cyl((x,y,r),'y',r,w,mat('#19191a',.55),56,.09)
    f=y+s*w/2
    cyl((x,f,r),'y',r*.7,.05,mat('#0d0d0e',.4),48,.01)
    ring=bpy.ops.mesh.primitive_torus_add;ring(location=(x+OFF[0],f+OFF[1]+s*.02,r),rotation=(math.pi/2,0,0),major_radius=r*.68,minor_radius=.06,major_segments=48,minor_segments=10)
    t=bpy.context.object;t.data.materials.append(mat(rim,.2,.7))
    for p in t.data.polygons:p.use_smooth=True
    for i in range(5):
        a=2*math.pi*i/5+.3
        for e in(-.13,.13):bar((x+.1*r*math.cos(a),f+s*.05,r+.1*r*math.sin(a)),(x+.67*r*math.cos(a+e),f+s*.05,r+.67*r*math.sin(a+e)),.1,mat(rim,.2,.7),.08)
    cyl((x,f+s*.06,r),'y',r*.17,.12,mat(rim,.2,.7),24)
def cutter(x,y,r):
    c=cyl((x,y,r),'y',r+.24,2.3,BLK,48,0);c.hide_render=True;c.hide_set(True);cuts.append(c)
def ip(P,x):
    for(a,b),(c,d) in zip(P,P[1:]):
        if a<=x<=c:return b+(d-b)*(x-a)/(c-a)
    return P[-1][1] if x>P[-1][0] else P[0][1]
# perfil: hombro (x,z), ancho (x,medio), cabina (base tras, techo tras, techo del, base del, altura)
K={
'super':dict(p=[(-8.6,2.75),(-7,3.05),(-4.4,3.1),(-1.5,2.75),(2,2.55),(5.4,2.45),(7.6,1.85),(9,1.25)],w=[(-8.6,3.7),(-6,4),(-2,3.75),(4,4),(7.6,3.7),(9,2.9)],c=(-6.6,-2.2,.3,4.6,4.15),wh=(-5.4,5.5),r=(1.3,1.2)),
'wedge':dict(p=[(-8.6,2.9),(-6,3.05),(-3,3),(1.5,2.6),(6,2.05),(9,1.35)],w=[(-8.6,3.9),(3,3.9),(9,3.6)],c=(-6.8,-2.4,.2,3.8,4.2),wh=(-5.4,5.3),r=(1.25,1.2)),
'muscle':dict(p=[(-9,2.9),(-6.5,3.15),(-3.2,3.15),(2,3),(6.5,2.85),(8.6,2.55),(9.2,2.2)],w=[(-9,3.7),(-5,4),(0,3.8),(5,3.95),(9.2,3.5)],c=(-7,-3.4,-.4,2.4,4.65),wh=(-5.5,5.6),r=(1.32,1.28)),
'jdm':dict(p=[(-8.6,2.95),(-5,3.1),(-2,2.95),(2.5,2.8),(6.5,2.5),(8.8,1.8)],w=[(-8.6,3.7),(-5,4),(0,3.75),(5,4),(8.8,3.3)],c=(-6.8,-2.8,0,3,4.55),wh=(-5.3,5.4),r=(1.28,1.28)),
'sedan':dict(p=[(-8.6,3),(-5.5,3.1),(-2,3),(3,2.95),(8,2.7),(8.7,2.5)],w=[(-8.6,3.6),(-5,3.95),(0,3.7),(5,3.95),(8.7,3.5)],c=(-6,-4.2,.2,2.6,5),wh=(-5.2,5.4),r=(1.25,1.25)),
'classic':dict(p=[(-8.6,2.6),(-6.6,3.05),(-3,3.05),(2,2.9),(6.5,2.75),(8.6,2.1)],w=[(-8.6,3.3),(-5,3.85),(0,3.65),(5,3.8),(8.6,3.1)],c=(-6.6,-3,-.6,2,4.6),wh=(-5.2,5.4),r=(1.25,1.25)),
'round':dict(p=[(-8.4,2.3),(-6.6,3),(-4,3.15),(2,2.85),(5,2.7),(7.2,2.25),(8.6,1.6)],w=[(-8.4,3.6),(-5,4.05),(0,3.65),(5,3.85),(8.6,3)],c=(-7.3,-2.2,.4,3,4.6),wh=(-5.1,5.2),r=(1.3,1.25)),
'open':dict(p=[(-8.6,2.6),(-6,3.05),(-3.6,3.1),(-3,2.75),(2,2.65),(5.4,2.5),(7.6,2),(9,1.4)],w=[(-8.6,3.6),(-5,4),(0,3.75),(5,4),(9,3)],c=None,wh=(-5.4,5.5),r=(1.3,1.25)),
'hatch':dict(p=[(-7,3),(-4,3.15),(2,3),(5.5,2.75),(7,2.3)],w=[(-7,3.8),(-4,4),(0,3.75),(4.5,4),(7,3.5)],c=(-6.6,-5.4,0,2.4,5.2),wh=(-4.4,4.4),r=(1.3,1.3)),
'suv':dict(p=[(-7.4,3.7),(-4,3.75),(3,3.7),(7,3.5),(7.6,3.3)],w=[(-7.4,3.8),(7.6,3.8)],c=(-7.1,-6.6,1.2,2.7,6.3),wh=(-4.7,4.8),r=(1.65,1.65),f=1.2),
'truck':dict(p=[(-9,3.8),(-2.6,3.8),(3.6,3.75),(8,3.5),(8.8,3.2)],w=[(-9,3.8),(8.8,3.8)],c=(-2.4,-1.9,1.6,3.4,6),wh=(-5.4,5.6),r=(1.7,1.7),f=1.2),
}
def generic(kind,c,a,op):
    k=K[kind];P,W=k['p'],k['w'];f=k.get('f',.55);x0,x1=P[0][0],P[-1][0];wr,wf=k['wh'];rr,rf=k['r']
    cuts.clear()
    for x,r in((wr,rr),(wf,rf)):
        for s in(-1,1):cutter(x,s*(ip(W,x)+.05),r)
    col=mat(c);acc=mat(a if a!='#222' else BLK);blk=mat(BLK,.25)
    xs=sorted({p[0] for p in P}|{x for x in range(math.ceil(x0),int(x1)+1,2) if all(abs(x-p[0])>.7 for p in P)})
    lowc=acc if 'side' in op else col
    xs=sorted({x for x in xs if min(abs(x-wr),abs(x-wf))>1.75}|{wr-1.7,wr-.8,wr+.8,wr+1.7,wf-1.7,wf-.8,wf+.8,wf+1.7})
    xs=[x for x in xs if x0<=x<=x1]
    def sz(x):
        z=ip(P,x)
        for wx,q in((wr,rr),(wf,rf)):
            d=abs(x-wx)
            if d<1.6:z=max(z,2*q+.62)
        return z
    for u,v in zip(xs,xs[1:]):
        zu,zv=ip(P,u),ip(P,v);wu,wv=ip(W,u),ip(W,v);i=2
        # costado inferior y superior
        for s in(1,-1):
            def side(zb0,zb1,zt0,zt1,do,m,cu=True):
                y0=(i,wu) if s>0 else(-wu,-i);y1=(i,wv) if s>0 else(-wv,-i)
                t=lambda z,w:(z,z-do) if s>0 else(z-do,z)
                hexa(u,v,y0,y1,(zb0,zb1),(t(zt0,wu),t(zt1,wv)),m,cut=True)
            m0=min(zu-.6,f+1.0);m1=min(zv-.6,f+1.0)
            m0=max(m0,f+.12);m1=max(m1,f+.12)
            side(f,f,m0,m1,0,lowc);side(m0+.01,m1+.01,sz(u),sz(v),.22,col)
        def cen(y0,y1,m,d=0):hexa(u,v,(y0,y1),(y0,y1),(f,f),((zu+d,zu+d),(zv+d,zv+d)),m)
        if 'S' in op:cen(-2,-1,col);cen(1,2,col);cen(-1,1,acc,.03)
        elif 'D' in op:cen(-2,-1.5,col);cen(1.5,2,col);cen(-.5,.5,col);cen(-1.5,-.5,acc,.03);cen(.5,1.5,acc,.03)
        else:cen(-2,0,col);cen(0,2,col)
    # bajos, splitter, faldones, difusor
    box(x0+.3,x1-.5,-3.1,3.1,.3,f+.1,blk)
    we=ip(W,x1);box(x1-1.5,x1+.35,-we-.15,we+.15,f-.25,f-.03,acc if 'side' in op else blk)
    sym(lambda y,z:box(wr+rr+.4,wf-rf-.4,y,z,f-.2,f+.08,blk),3.0,3.95)
    # frente
    zf=ip(P,x1);h=kind
    box(x1-.3,x1+.06,-we+.9,we-.9,f+.12,max(f+.35,zf-.55),blk)
    lx=x1-.02
    clear=mat('#fff6df',.08,0,.6);red=mat('#d01018',.1,0,.5)
    if h in('round','classic','hatch') or 'lamps' in op:
        for s in(-1,1):
            xx=x1-.25 if h!='round' else x1-1.1;zz=max(zf-.35,f+.8) if h!='round' else ip(P,xx)-.15
            cyl((xx+.3,s*(we-.75),zz),'x',.52,.5,mat('#c9ccd0',.2,.6));cyl((xx+.55,s*(we-.75),zz),'x',.42,.1,clear)
        if 'lamps' in op:
            for y in(-1.4,-.5,.5,1.4):cyl((x1+.3,y,zf-.1),'x',.42,.35,blk);cyl((x1+.5,y,zf-.1),'x',.34,.06,clear)
    elif h in('muscle','sedan','suv','truck'):
        for s in(-1,1):
            for y in((we-.55,) if h!='sedan' else(we-.5,we-1.25)):cyl((x1+.05,s*y,zf-.5),'x',.33,.14,clear)
        for y in range(-2,3):box(x1,x1+.1,y*.75-.04,y*.75+.04,f+.5,zf-.4,mat('#8e9296',.3,.5),bev=.01)
    else: # faros rasgados sobre el capó
        xa=x1-2.1
        for s in(-1,1):
            ya=(we-.25)*s
            bar((x1-.75,s*(we-.75),ip(P,x1-.75)+.0),(xa,s*(ip(W,xa)-.6),ip(P,xa)-.02),.34,clear,.12)
    # luces traseras
    zr=ip(P,x0);wb=ip(W,x0);sym(lambda y,z:box(x0-.08,x0+.2,y,z,zr-.75,zr-.4,red),wb-1.5,wb-.2);box(x0-.05,x0+.3,-wb+1.4,wb-1.4,f+.2,zr-.35,blk)
    for s in(-1,1):cyl((x0-.1,s*.8,f+.35),'x',.26,.5,mat('#b9bcc0',.2,.8))
    # puertas y espejos
    # cabina
    if k['c']:
        b0,r0,r1,b1,H=k['c'];g=glass();zb=ip(P,b0)-.1;zw=ip(P,b1)-.1;w0=min(ip(W,b0),ip(W,r0))-.65;w1=ip(W,b1)-.65;wt=w0-.75 if h not in('suv','truck') else w0-.25
        def tz(xa,xb,za0,zb0,ha,hb,wa0,wa1,wb0,wb1,m):
            v=[(xa,-wa0,za0),(xa,-wa1,ha),(xa,wa0,za0),(xa,wa1,ha),(xb,-wb0,zb0),(xb,-wb1,hb),(xb,wb0,zb0),(xb,wb1,hb)];obj(v,F,m,bev=.04)
        zm0,zm1=ip(P,r0)-.3,ip(P,r1)-.3
        tz(b0,r0,zb-.2,zm0,zb+.05,H,w0,w0-.02,w0,wt,g);tz(r0,r1,zm0,zm1,H,H,w0,wt,w0,wt,g);tz(r1,b1,zm1,zw-.2,H,zw+.05,w0,wt,w1,w1-.02,g)
        rt=acc if 'S' in op and False else col
        hexa(r0-.25,r1+.2,(-wt-.08,wt+.08),(-wt-.08,wt+.08),(H-.12,H-.12),((H+.12,H+.12),(H+.12,H+.12)),blk if ('low' in op or 'fin' in op) else col)
        if 'S' in op:box(r0-.25,r1+.2,-1,1,H,H+.15,acc)
        if 'D' in op:sym(lambda y,z:box(r0-.25,r1+.2,y,z,H,H+.15,acc),.5,1.5)
        for s in(-1,1):
            bar((b1,s*w1,zw+.05),(r1,s*wt,H),.24,col);bar((b0,s*w0,zb+.05),(r0,s*wt,H),.3 if h!='sedan' else .4,col)
            xm=(r0+r1)/2-.3;bar((xm,s*(w0+.01),ip(P,xm)-.1),(xm,s*(wt+.01),H),.28,col if h not in('super','wedge') else blk)
            if h=='suv':bar((-3.9,s*(w0+.01),ip(P,-3)-.1),(-3.9,s*(wt+.01),H),.28,col)
            xe=b1-.7;yy=ip(W,xe);bar((xe,s*(yy-.6),ip(P,xe)+.1),(xe,s*(yy+.1),ip(P,xe)+.45),.14,blk);box(xe-.25,xe+.2,min(s*(yy-.05),s*(yy+.55)),max(s*(yy-.05),s*(yy+.55)),ip(P,xe)+.28,ip(P,xe)+.68,acc if 'side' in op else col)
        if h in('suv','truck'):studs(r0+.2,r0+.2+int(r1-r0),-2,2,H+.12,col,False)
        else:studs(r1-1.0,r1,-1,1,H+.12+(.03 if 'S' in op else 0),acc if 'S' in op else(blk if 'low' in op or 'fin' in op else col),False)
        if 'louvre' in op or h=='super' and not 'scoop' in op:
            n=5
            for i in range(n):
                t=(i+.7)/n;x=r0+(b0-r0)*t;z=H+(zb+.05-H)*t;ww=wt+(w0-wt)*t-.35;box(x-.18,x+.18,-ww,ww,z,z+.14,blk if 'louvre' in op or True else col,bev=.02)
        if 'scoop' in op and h in('super',):
            box(r0-1.1,r0+.7,-.8,.8,H-.1,H+.55,col);box(r0+.68,r0+.76,-.6,.6,H+.14,H+.45,blk,bev=.01)
        if 'light' in op:box(-1.3,-.6,-1.7,1.7,H+.1,H+.4,mat('#ff9a10',.1,0,1))
    else:
        box(-3,1.8,-2.6,2.6,1.6,2.72,blk);
        for s in(-1,1):box(-2.8,-1.9,s*1.35-.8,s*1.35+.8,2.6,3.9,mat('#6b4a33' if a=='#fff' else '#2c2c2e',.4))
        g=glass();hexa(1.7,2.3,(-2.7,2.7),(-2.9,2.9),(2.5,2.5),((3.5,3.5),(2.6,2.6)),g)
        cyl((1.2,1.3,3.05),'x',.5,.1,blk)
        for s in(-1,1):hexa(-5.6,-2.9,(s*1.35-.5,s*1.35+.5),(s*1.35-.7,s*1.35+.7),(2.8,2.8),((3.1,3.1),(3.75,3.75)),col)
        helmet(-1.5,1.35,3.4,a)
    # capó / cola
    b1=k['c'][3] if k['c'] else 2.3
    hx=(b1+x1)/2
    if h in('muscle','jdm','sedan','classic','hatch','suv','truck'):
        z=max(ip(P,hx-.8),ip(P,hx+.8))
        if 'blower' in op:
            box(hx-1.3,hx+.5,-.9,.9,z-.3,z+.55,mat('#b9bcc0',.2,.8));box(hx-1,hx+.4,-.7,.7,z+.55,z+1.0,blk);[cyl((hx+.45,y,z+.78),'x',.2,.1,mat('#b9bcc0',.2,.8)) for y in(-.4,.4)]
        elif h in('muscle','jdm') :
            sym(lambda y,q:hexa(hx-1.2,hx+.6,(y,q),(y,q),(z-.5,z-.5),((z+.22,z+.22),(z-.05,z-.05)),blk),.45,1.35) if 'D' not in op else hexa(hx-1.6,hx+.9,(-.9,.9),(-.9,.9),(z-.5,z-.5),((z+.4,z+.4),(z-.05,z-.05)),acc)
        else:
            q=min(ip(P,b1+.3),ip(P,b1+1.3));studs(b1+.3,b1+1.3,-3,3,q+.12,col)
    else:
        for s in(-1,1):hexa(hx-1.1,hx+.7,(s*1.2-.55,s*1.2+.55),(s*1.3-.4,s*1.3+.4),(1,1),((ip(P,hx-1.1)+.06,)*2,(ip(P,hx+.7)+.06,)*2),blk)
    xd=x0+.3
    if h in('muscle','sedan','classic','jdm','open') or h=='super' and 'wing0' not in op and 'wing2' not in op:q=min(ip(P,xd),ip(P,xd+1))+.12;studs(xd,xd+1,-3,3,q,acc if 'S' in op else col)
    if h=='truck':
        box(-8.6,-2.8,-2.7,2.7,3.2,3.86,blk);
        for s in(-1,1):studs(-8.5,-3.5,s*3.25-.5,s*3.25+.5,3.95,col)
        bar((-3,-2.7,3.8),(-3,-2.7,5.8),.3,blk);bar((-3,2.7,3.8),(-3,2.7,5.8),.3,blk);bar((-3,-2.7,5.8),(-3,2.7,5.8),.3,blk)
    if h in('suv','truck') or 'flare' in op:
        for x,r in((wr,rr),(wf,rf)):
            for s in(-1,1):
                y=s*(ip(W,x)+.12)
                for i in range(9):
                    t0=math.pi*i/9;t1=math.pi*(i+1)/9;R=r+.34;bar((x+R*math.cos(t0),y,r+R*math.sin(t0)),(x+R*math.cos(t1),y,r+R*math.sin(t1)),.45,blk,.22)
    if 'spare' in op:
        r=1.35;cyl((x0-.5,0,3.6),'x',r,.9,mat('#19191a',.55),48,.09);cyl((x0-.98,0,3.6),'x',.8,.1,mat('#c9ccd0',.2,.7))
        if h=='suv':
            for s in(-1,1):bar((-6.3,s*2.6,6.62),(.9,s*2.6,6.62),.14,blk)
    if 'fin' in op:hexa(x0+.2,-1,(-.1,.1),(-.1,.1),(2.8,3.5),((5,5),(4.4,4.4)),blk)
    zz=ip(P,x0+.6)
    lv=1 if 'wing1' in op else 2 if 'wing2' in op else 3 if 'wing3' in op else 0
    wm=acc
    if lv==1:hexa(x0-.35,x0+1.1,(-3.5,3.5),(-3.5,3.5),(zz+.42,zz+.32),((zz+.68,)*2,(zz+.5,)*2),wm);sym(lambda y,q:box(x0+.2,x0+.8,y,q,zz-.2,zz+.45,blk),2.2,2.6)
    if lv==2:
        t=zz+1.75 if h!='hatch' else 5.3
        for s in(-1,1):bar((x0+1.1,s*1.5,zz-.2),(x0+.3,s*1.5,t),.22,blk,.5)
        hexa(x0-.75,x0+1,(-4,4),(-4,4),(t+.12,t-.05),((t+.34,)*2,(t+.1,)*2),wm);sym(lambda y,q:box(x0-.9,x0+1.1,y,q,t-.45,t+.6,wm),3.95,4.12)
    if lv==3:
        t=zz+1.35;sym(lambda y,q:hexa(x0-.1,x0+2,(y,q),(y,q),(zz-.3,zz-.3),((t,t),(t-.1,t-.1)),col),3.45,3.85);box(x0-.3,x0+1.3,-3.85,3.85,t-.1,t+.18,col)
    race='wing2' in op or 'wing3' in op or 'lamps' in op
    Wf=lambda x:max(ip(W,x-.8),ip(W,x+.8))
    tall=h in('suv','truck');zd=(2.55 if tall else 1.72);xd=.1 if not h=='hatch' else 0
    ink='#f2f2ee' if lum(c)<.33 else '#0d0d10';li='#f2f2ee' if lum(a if 'side' in op and a!='#222' else c)<.33 else '#0d0d10'
    deco(0,0,0,0,Wf,c,a,race,zd,xd)
    if race:
        w_=WORDS[int(NUM[1])%len(WORDS)]
        for s in(-1,1):
            rt=(1,0,0) if s<0 else(-1,0,0);xx=(wr+rr+xd-1)/2+.1;txt(w_,(xx,s*(Wf(xx)+.03),zd-.1 if 'side' not in op else 2.05),rt,(0,0,1),.95,ink,.02,max(1.3,xd-1-wr-rr-.5))
    # emblema y numero en el capo
    xa,xb=(x1-2.4,x1-.9) if h not in('muscle','sedan','suv','truck','hatch') else(x1-1.7,x1-.6)
    za,zb_=ip(P,xa),ip(P,xb);up=(xa-xb,0,za-zb_);xm=(xa+xb)/2
    emblem((xm+.35,0,ip(P,xm+.35)+.05),(0,1,0),up,.52,a if a!='#222' else '#d00a0a')
    # placa con el numero del set
    if not race:
        box(x1+.08,x1+.17,-1,1,f+.12,f+.62,mat('#f2f2ee',.3),bev=.02);txt(NUM[1],(x1+.18,0,f+.37),(0,1,0),(0,0,1),.6,'#0d0d10',.01,1.8)
    # mas studs: fila de parachoques trasero y capo
    for x,r in((wr,rr),(wf,rf)):
        for s in(-1,1):
            for d in(-.5,.5):stud(x+d,s*(ip(W,x)-.85),sz(x)-.1,col)
    for x,r in((wr,rr),(wf,rf)):
        for s in(-1,1):wheel(x,s*(ip(W,x)-.5),r,1.15,'#c9ccd0' if c in('#101013','#d00a0a','#0050c8','#00594a','#1b1c20','#00502c') else '#4a4c50')
FONT=None
NUM=['00','00000']
WORDS=['PISTA','TURBO','RAPIDO','BLOQUE','NITRO','PISTON','RAYO','MOTOR']
def lum(h):
    r,g,b,_=lin(h);return .21*r+.72*g+.07*b
def txt(t,org,right,up,size,m,lift=.02,wmax=None):
    global FONT
    FONT=bpy.data.fonts.load(FP_,check_existing=True)
    cu=bpy.data.curves.new('t','FONT');cu.body=t;cu.font=FONT;cu.size=size;cu.extrude=.006;cu.align_x='CENTER';cu.align_y='CENTER';cu.resolution_u=4;cu.shear=.12
    ob=bpy.data.objects.new('t',cu);bpy.context.collection.objects.link(ob);cu.materials.append(mat(m,.3))
    R,U=V(right).normalized(),V(up).normalized();N=R.cross(U);p=V(org)+V((OFF[0],OFF[1],0))+N*lift
    M=Matrix((R,U,N)).transposed().to_4x4();M.translation=p
    bpy.context.view_layer.update()
    if wmax and ob.dimensions.x>wmax:M=M@Matrix.Scale(wmax/ob.dimensions.x,4)
    ob.matrix_world=M
def disc(org,right,up,r,m,lift=.01,n=40,sq=1):
    R,U=V(right).normalized(),V(up).normalized();N=R.cross(U);o_=V(org)+N*lift
    v=[tuple(o_+R*r*math.cos(2*math.pi*i/n)*sq+U*r*math.sin(2*math.pi*i/n)) for i in range(n)];v+=[tuple(V(p)+N*.012) for p in v]
    obj(v,[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat(m,.3),bev=0)
def emblem(org,right,up,r,a): # emblema inventado: escudo redondo con cuatro studs
    a='#d00a0a' if lum(a)>.6 or lum(a)<.02 else a
    disc(org,right,up,r,'#ffcd00');disc(org,right,up,r*.84,a,.022)
    R,U=V(right).normalized(),V(up).normalized()
    for i in(-1,1):
        for j in(-1,1):disc(V(org)+R*r*.32*i+U*r*.32*j,right,up,r*.22,'#f2f2ee',.034,20)
def roundel(org,right,up,r):
    disc(org,right,up,r,'#0d0d10');disc(org,right,up,r*.92,'#f2f2ee',.02);txt(NUM[0],org,right,up,r*1.35,'#0d0d10',.04,r*1.5)
def deco(x0f,x1f,zf0,zf1,slopeW,c,a,race,zd,xd):
    ink='#f2f2ee' if lum(c)<.33 else '#0d0d10'
    for s in(-1,1):
        rt=(1,0,0) if s<0 else(-1,0,0);y=slopeW(xd)
        if race:
            roundel((xd,s*(y+.02),zd),rt,(0,0,1),1.0)
        else:emblem((slopeW and 3.15,s*(slopeW(3.15)+.03),zd+.2),rt,(0,0,1),.42,a)
def helmet(x,y,z,a):
    m=mat(a if a!='#222' else '#f4f4f4');cyl((x,y,z-.35),'z',.55,.9,mat('#e9e9e9'))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.66,location=(x+OFF[0],y+OFF[1],z+.45),segments=40,ring_count=24);s=bpy.context.object;s.scale=(1,.92,1);s.data.materials.append(m);[setattr(p,'use_smooth',True) for p in s.data.polygons]
    box(x+.25,x+.68,y-.45,y+.45,z+.3,z+.68,glass(),bev=.12)
def f1(c,a,op):
    col=mat(c);acc=mat(a if a!='#222' else BLK);blk=mat(BLK,.25)
    hexa(-6.5,4,(-3.2,3.2),(-2,2),(.3,.3),((.55,.55),(.55,.55)),blk);box(4,5.2,-1,1,.35,.7,blk)
    # monocasco y nariz
    N=[(-7.6,.5,1.6,2.0),(-5.5,.7,.6,2.7),(-3.2,.95,.55,3.5),(-1.7,1.1,.55,3.75),(-1.2,1.35,.55,2.55),(1.2,1.35,.55,2.5),(3.6,1.05,.65,2.25),(6.2,.8,.75,1.7),(8.7,.55,.75,1.15)]
    for i,((x0,w0,b0,t0),(x1,w1,b1,t1)) in enumerate(zip(N,N[1:])):
        m=acc if i==7 else col;hexa(x0,x1,(-w0,0),(-w1,0),(b0,b1),((t0-.18,t0),(t1-.18,t1)),m);hexa(x0,x1,(0,w0),(0,w1),(b0,b1),((t0,t0-.18),(t1,t1-.18)),m)
    box(-1.72,-1.62,-.42,.42,2.95,3.5,blk,bev=.02);hexa(-7,-2.6,(-.08,.08),(-.08,.08),(1.9,3),((3.1,3.1),(3.7,3.7)),acc)
    for x in(-2.4,):stud(x,0,3.6,acc)
    for s in(-1,1):
        S=[(-6,.9,1.4),(-3.6,2.2,2.0),(-1,3.0,2.35),(.9,3.1,2.3)]
        for(x0,w0,t0),(x1,w1,t1) in zip(S,S[1:]):
            y0=(.7,w0) if s>0 else(-w0,-.7);y1=(1,w1) if s>0 else(-w1,-1);q=lambda t:(t,t-.25) if s>0 else(t-.25,t)
            hexa(x0,x1,y0,y1,(.56,.56),(q(t0),q(t1)),col);
        box(.86,.96,min(s*1.5,s*2.9),max(s*1.5,s*2.9),1.1,1.95,blk,bev=.03)
        yy=(2.95,3.16) if s>0 else(-3.16,-2.95);box(-2.6,.6,yy[0],yy[1],1.05,1.65,acc)
        y=(1.5,2.5) if s>0 else(-2.5,-1.5);studs(-1,0,y[0],y[1],2.42,col)
        for x,r,w in((-5.6,1.45,1.6),(5,1.4,1.25)):
            Y=s*(4.0-(w/2-.55));wheel(x,s*(4.1 -w/2+.3),r,w,'#3b3d40' if a!='#222' else '#c9ccd0')
            for dx in(-.7,.7):
                bar((x+dx,s*.8,1.25),(x,s*3.2,1.0),.14,blk);bar((x+dx,s*.8,1.8 if x>0 else 2.0),(x,s*3.2,1.8),.14,blk)
        bar((.9,s*1.5,2.4),(.9,s*2.2,2.95),.1,blk);box(.8,1.05,min(s*1.9,s*2.6),max(s*1.9,s*2.6),2.85,3.15,acc)
    # halo
    pts=[(-1.3,1.15,3.35),(.2,1.1,3.45),(1.1,.7,3.4),(1.45,0,3.35),(1.1,-.7,3.4),(.2,-1.1,3.45),(-1.3,-1.15,3.35)]
    for p,q in zip(pts,pts[1:]):bar(p,q,.24,blk)
    bar((1.45,0,3.35),(2.1,0,2.4),.2,blk)
    box(-1.1,1.1,-.85,.85,2.4,2.58,blk);helmet(-.35,0,2.75,a)
    ink='#f2f2ee' if lum(a if a!='#222' else BLK)<.33 else '#0d0d10';w_=WORDS[int(NUM[1])%len(WORDS)]
    for s in(-1,1):
        rt=(1,0,0) if s<0 else(-1,0,0);txt(w_,(-1,s*3.17,1.35),rt,(0,0,1),.8,ink,.02,3)
        roundel((-7.95,s*3.07,3.2),rt,(0,0,1),.75)
    txt(NUM[0],(4.9,0,2.02),(0,1,0),(-2.6,0,.55),1.05,'#f2f2ee' if lum(c)<.33 else '#0d0d10',.03,1.25)
    for x in(-5,-4):stud(x,.35,ip([(-5.5,2.65),(-3.2,3.4)],x),col);stud(x,-.35,ip([(-5.5,2.65),(-3.2,3.4)],x),col)
    # alerones
    box(7.5,8.4,-4,4,.42,.58,acc);box(7.2,7.7,-3.9,-1,.62,.8,col);box(7.2,7.7,1,3.9,.62,.8,col);sym(lambda y,z:box(7,8.6,y,z,.35,1.1,acc),3.95,4.12)
    for s in(-1,1):bar((-7,s*.4,1.6),(-7.6,s*.4,3.4),.2,blk,.4)
    box(-8.6,-7.2,-2.9,2.9,3.3,3.5,blk);hexa(-8.8,-8,(-2.9,2.9),(-2.9,2.9),(3.75,3.6),((3.95,)*2,(3.75,)*2),acc);sym(lambda y,z:box(-8.9,-7,y,z,2.3,4.1,acc),2.88,3.06)
    box(-7.9,-7.7,-.25,.25,1.5,2,mat('#d01018',.1,0,1))
def lmp(c,a,op):
    col=mat(c);acc=mat(a if a!='#222' else BLK);blk=mat(BLK,.25);cuts.clear()
    for x,r in((-5.6,1.35),(5.4,1.3)):
        for s in(-1,1):cutter(x,s*4.05,r)
    box(-9,8.8,-3.8,3.8,.3,.6,blk);box(7.6,9.6,-4,4,.28,.48,acc)
    FP=[(-9,2.3),(-7.2,2.95),(-5,3.1),(-2.6,2.3),(.5,1.75),(3,2.2),(5.2,2.95),(7,2.5),(9,1.05)]
    CP=[(-9,1.8),(-5,2.2),(-2,2.2),(3,1.9),(6,1.5),(9,.95)]
    xs=[-9,-7.2,-5,-2.6,-1,.5,3,5.2,7,9]
    for u,v in zip(xs,xs[1:]):
        for s in(-1,1):
            y=(2.2,4) if s>0 else(-4,-2.2);t=lambda z:(z,z-.3) if s>0 else(z-.3,z)
            m=acc if u in(-1,.5) else col;hexa(u,v,y,y,(.6,.6),(t(ip(FP,u)),t(ip(FP,v))),m,cut=True)
        if 'S' in op:
            for q,m,d in(((-2.2,-1),col,0),((-1,1),acc,.03),((1,2.2),col,0)):hexa(u,v,q,q,(.6,.6),((ip(CP,u)+d,)*2,(ip(CP,v)+d,)*2),m)
        else:
            for q in((-2.2,0),(0,2.2)):hexa(u,v,q,q,(.6,.6),((ip(CP,u),)*2,(ip(CP,v),)*2),col)
    g=glass()
    L=[(-4,1.5,1.1,3.1),(-1.6,1.9,1.35,3.95),(.4,2.0,1.4,3.95),(3.4,1.8,1.7,2.0)]
    for(x0,w0,t0,h0),(x1,w1,t1,h1) in zip(L,L[1:]):
        obj([(x0,-w0,1.8),(x0,-t0,h0),(x0,w0,1.8),(x0,t0,h0),(x1,-w1,1.7),(x1,-t1,h1),(x1,w1,1.7),(x1,t1,h1)],F,g if x0>-3 else col)
    box(-1.9,.6,-1.42,1.42,3.88,4.1,acc if 'S' in op else col);studs(-1,0,-1,1,4.1,acc if 'S' in op else col,False)
    for s in(-1,1):
        bar((3.4,s*1.8,2.0),(.4,s*1.42,3.95),.22,col);bar((-1.5,s*1.92,2),(-1.5,s*1.4,3.95),.26,blk)
        for x in(-6.2,-5.2):[box(x-.1,x+.1,min(s*2.6,s*3.5),max(s*2.6,s*3.5),3.0,3.14,blk,bev=.02)]
        for d in(0,.55):bar((8.1-d,s*(3.3),ip(FP,8.1-d)-.02),(7.3-d,s*3.3,ip(FP,7.3-d)+.0),.36,mat('#fff6df',.08,0,.6),.12)
        box(-9.1,-8.9,min(s*2.6,s*3.7),max(s*2.6,s*3.7),1.7,1.95,mat('#d01018',.1,0,1))
        bar((3.4,s*2.9,2.3),(3.4,s*3.1,3),.12,blk);box(3.2,3.6,min(s*2.75,s*3.45),max(s*2.75,s*3.45),2.95,3.3,acc)
    hexa(-8.8,-2,(-.1,.1),(-.1,.1),(1.8,3.6),((4.1,4.1),(4.1,4.1)),acc if 'S' not in op else col);box(-2.1,-1.6,-.6,.6,4,4.6,col);box(-1.62,-1.54,-.42,.42,4.12,4.48,blk,bev=.01)
    w_=WORDS[int(NUM[1])%len(WORDS)];ink='#f2f2ee' if lum(a if a!='#222' else BLK)<.33 else '#0d0d10'
    for s in(-1,1):
        rt=(1,0,0) if s<0 else(-1,0,0);roundel((-3.05,s*4.0,1.45),rt,(0,0,1),.82);txt(w_,(1.6,s*4.0,1.12),rt,(0,0,1),.85,ink,.02,3)
        for x in(-6.1,-5.1):stud(x,s*3.7-s*.5,ip(FP,x)-.2,col)
    kk='#f2f2ee' if lum((a if a!='#222' else BLK) if 'S' in op else c)<.33 else '#0d0d10'
    txt(NUM[0],(5,0,ip(CP,5)+.05),(0,1,0),(-3,0,.4),2,kk,.03,2);emblem((7.6,0,ip(CP,7.6)+.04),(0,1,0),(-3,0,.55),.48,a)
    t=4.0
    for s in(-1,1):bar((-8,s*1.5,2),(-8.8,s*1.5,t),.2,blk,.5)
    hexa(-9.8,-8.2,(-3.9,3.9),(-3.9,3.9),(t+.1,t-.05),((t+.3,)*2,(t+.1,)*2),acc);sym(lambda y,z:box(-9.9,-8,y,z,t-1.4 if 'hi' in op else t-.5,t+.5,acc),3.88,4.05)
    for x,r in((-5.6,1.35),(5.4,1.3)):
        for s in(-1,1):wheel(x,s*3.5,r,1.15,'#c9ccd0')
def drag(c,a,op):
    col=mat(c);acc=mat(a);blk=mat(BLK,.25);ch=mat('#b9bcc0',.2,.8)
    N=[(-9,1,2),(-6,1.3,3),(-3.4,1.4,3.2),(-1,1.3,2.6),(5,.9,1.7),(11,.5,1.1),(13,.35,.8)]
    for i,((x0,w0,t0),(x1,w1,t1)) in enumerate(zip(N,N[1:])):
        for q in(-1,1):hexa(x0,x1,(0,w0) if q>0 else(-w0,0),(0,w1) if q>0 else(-w1,0),(.6,.6),((t0,t0),(t1,t1)),acc if i in(4,) else col)
    box(-9.5,-5.6,-.8,.8,2.6,3.9,ch);box(-9,-6.2,-.6,.6,3.9,4.6,blk)
    for s in(-1,1):
        for i in range(4):bar((-8.8+i*.8,s*.9,3.2),(-9.2+i*.8,s*1.9,4.2),.28,ch)
        wheel(-7,s*2.7,2.2,2.2);wheel(12,s*1.4,.8,.5)
        bar((-9,s*.5,3.6),(-10,s*.5,7),.2,blk)
    helmet(-3.4,0,3.4,a);bar((-4.4,-1,3),(-4.4,-.8,5.3),.2,blk);bar((-4.4,1,3),(-4.4,.8,5.3),.2,blk);bar((-4.4,-.8,5.3),(-4.4,.8,5.3),.2,blk)
    hexa(-11,-9.2,(-2.6,2.6),(-2.6,2.6),(7.2,7),((7.45,)*2,(7.2,)*2),col);sym(lambda y,z:box(-11.1,-9,y,z,6.4,7.8,acc),2.58,2.76)
    box(12,14,-1.8,1.8,.4,.6,acc);studs(-2,1,-1,1,2.6,col)
def hotrod(c,a,op):
    col=mat(c);acc=mat(a);blk=mat(BLK,.25);ch=mat('#b9bcc0',.2,.8);g=glass()
    box(-6.5,7,-1.3,1.3,.7,1.2,blk);box(-6,-.2,-2.1,2.1,1.2,3.4,col);box(-6.3,-5.8,-1.9,1.9,1.4,3,col)
    box(-4.8,-.4,-1.95,1.95,3.4,4.7,g);box(-5,-.2,-2.1,2.1,4.7,5.0,col);studs(-4.5,-.5,-2,2,5.0,col,False)
    for x in(-4.9,-.35):
        for y in(-2,2):bar((x,y,3.3),(x,y,4.8),.25,col)
    box(.2,3.8,-.8,.8,1.2,2.9,ch);box(.8,3.2,-.6,.6,2.9,3.6,blk);box(4.3,4.9,-1.2,1.2,1.1,3.3,ch);box(4.86,4.96,-1,1,1.3,3.1,blk,bev=.01)
    for s in(-1,1):
        for i in range(4):bar((.6+i*.85,s*.8,2.3),(.3+i*.85,s*1.7,1.5),.26,ch)
        hexa(-6,-.2,(s*2.2-.12,s*2.2+.12),(s*2.2-.12,s*2.2+.12),(1.5,1.5),((2,2),(2.4,2.4)),acc)
        wheel(-4.4,s*3,1.75,1.7);wheel(5.6,s*2.4,1.2,1);bar((5.6,0,1.2),(5.6,s*2,1.2),.25,ch);cyl((5,s*1.55,2.4),'x',.4,.5,ch);cyl((5.26,s*1.55,2.4),'x',.33,.06,mat('#fff6df',.08,0,.6))
def build(spec,op,off):
    global OFF
    OFF[:]=off;t,c,a=spec.split(',');c=ABS.get(c,c);a=ABS.get(a,a);op=op.split()
    if t=='f1':f1(c,a,op);return
    kind=op[0] if op else {'gt':'super','coupe':'muscle','rally':'hatch'}.get(t,t)
    {'lmp':lmp,'drag':drag,'hotrod':hotrod}.get(kind,lambda *z:generic(kind,*z))(c,a,op[1:])
FLOOR={2015:'#f5c400',2016:'#36aebf',2017:'#f7a01c',2018:'#58ab41',2019:'#5a93db',2020:'#e4c98a',2021:'#9a7bd0',2022:'#36aebf',2023:'#f7a01c',2024:'#58ab41',2025:'#5a93db',2026:'#f5c400',2027:'#36aebf'}
def floor(rw,c,hero=False):
    me=bpy.data.meshes.new('f');me.from_pydata([(-120,-120,-.4),(120,-120,-.4),(120,120,-.4),(-120,120,-.4)],[],[(0,1,2,3)]);f=bpy.data.objects.new('f',me);bpy.context.collection.objects.link(f);me.materials.append(mat(c,.3))
    OFF[:]=(0,0)
    g=bpy.data.meshes.new('g');g.from_pydata([(x+.5,y+.5,-.4) for x in range(-60,46) for y in range(-40,62) if (abs(y+.5)>rw if not hero else (x>=12 or x<-12))],[],[]);go=bpy.data.objects.new('g',g);bpy.context.collection.objects.link(go);go.instance_type='VERTS'
    cyl((0,0,.1),'z',.3,.2,mat(c,.3),24,.03);so=bpy.context.collection.objects[-1];so.parent=go
    t=mat('#8d9398',.28)
    if hero:
        for i in range(-13,15):
            for x in range(-12,12,4):box(x,x+4,i*4+(x//4%2)*2,i*4+4+(x//4%2)*2,-.38,0,t,bev=.05)
        return
    for i in range(-15,12):
        for y in range(-rw,rw,4):
            o_=2 if (y//4)%2 else 0;box(i*4+o_,i*4+4+o_,y,min(y+4,rw),-.38,0,t,bev=.05)
def scene(w,h,spp,road=6,color='#36aebf'):
    bpy.ops.wm.read_factory_settings(use_empty=True);mats.clear()
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=spp;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.render.film_transparent=False
    s.view_settings.view_transform='Standard';s.render.resolution_x,s.render.resolution_y=w,h;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;bg=next((n for n in wd.node_tree.nodes if n.type=='BACKGROUND'),None);bg.inputs[0].default_value=(1,1,1,1);bg.inputs[1].default_value=.38
    def light(loc,tgt,size,e):
        l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=size;ob=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(ob);ob.location=loc;ob.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler()
    light((6,-14,20),(0,0,1),9,3900);light((22,6,10),(0,0,2),7,1500);light((-16,-12,9),(0,0,2),6,900)
    floor(road or 6,color,road==0)
    return s
def cam(s,tgt,scale,az=-52,el=24):
    c=bpy.data.cameras.new('c');c.type='PERSP';c.lens=95;ob=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(ob);a,e=math.radians(az),math.radians(el);d=scale*2.72
    ob.location=V(tgt)+V((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)))*d;ob.rotation_euler=(V(tgt)-ob.location).to_track_quat('-Z','Y').to_euler();s.camera=ob
def render(S,w=512,h=328,spp=28):
    id,d=S[1],S[6].split(';');ops=O.get(id,('','')) ;NUM[:]=[id[-2:],id];s=scene(w,h,spp,6 if len(d)==1 else 12,FLOOR[int(S[0])])
    if len(d)==1:build(d[0],ops[0],(0,0));cam(s,(.35,-.2,1.9),21.8)
    else:build(d[0],ops[0],(1.5,-5.6));build(d[1],ops[1] if len(ops)>1 else '',(-1.5 if 'drag' not in ops[0] else 2,5.8));cam(s,(.4,0,2),29.5 if 'drag' not in ops[0] else 33,el=28)
    s.render.filepath=f'{OUT}/{id}.png';bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    want=sys.argv[1:]
    for S in SETS:
        if want and S[1] not in want:continue
        if not want and os.path.exists(f'{OUT}/{S[1]}.png'):continue
        t=time.time();render(S);print(S[1],round(time.time()-t,1),flush=True)
