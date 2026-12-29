from cars import *
s=scene(1800,640,36,0,'#c8102e')
NUM[:]=['27','2027']
L=[('muscle,#2a2a2c,#f3d21b','muscle blower S',(-2,20)),('super,#1f56b3,#fff','super wing2 S',(-2,10)),('f1,#ff7d0a,#222','',(1.5,0)),('lmp,#f4f4f4,#1f56b3','lmp S',(-2,-10)),('gt,#f3d21b,#222','wedge wing3 louvre',(-2,-20))]
for a,b,c in L:build(a,b,c)
cam(s,(-.5,0,2.4),53,az=-14,el=20)
s.render.filepath=OUT+'/hero.png';bpy.ops.render.render(write_still=True)
