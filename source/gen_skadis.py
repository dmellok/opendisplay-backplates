"""IKEA SKADIS versions of the OpenDisplay rear shells. Writes one solidcraft-cli script per kit/orientation into ./build.
Put Seeed's rear-shell STEP files next to this script first (see the README)."""
import json,os
S=os.path.dirname(os.path.abspath(__file__))
os.makedirs(S+'/build',exist_ok=True)
# zin: inner flat face (print bed face). zp: furthest outward feature = face that rests on the board. Outward is -Z.
kits={
 '7.3':dict(stp=S+'/seeed_7.3_rear_shell_332000205.stp', body='7-3_BACK_V1', zin=-46.56637, zp=-51.42337,
   L=dict(c=[-43.81,36.19], top=-58.0), P=dict(c=[-55.8,24.2], top=-63.0)),
 '4.26':dict(stp=S+'/seeed_4.26_rear_shell_332000199.stp', body='4-26_BACK', zin=-46.662746, zp=-59.75,
   L=dict(c=[-43.65,36.35], top=-29.0), P=dict(c=[-20.5,19.5], top=-52.0)),
}
W=4.5; PW=10.0; PL=16.0
# hook profile: u along the drop direction, w outward from the pedestal face
PROF=[(0,-1),(9,-1),(9,4.4),(14,9.4),(14,12.4),(5,12.4),(0,7.4)]
for k,v in kits.items():
  for o in 'LP':
    cmds=[{"command":"file.insert_step","params":{"path":v['stp'],"name":"Rear"}}]
    zs=v['zin']-0.6; h=zs-v['zp']; cz=(zs+v['zp'])/2
    for i,c in enumerate(v[o]['c']):
      top=v[o]['top']; mid=top-1+PL/2
      if o=='L':
        ped=dict(center=[c,mid,cz],length=PW,width=PL,height=h)
        sk=dict(plane="YZ",offset=c-W/2); pts=[[top+u, v['zp']-w] for u,w in PROF]
      else:
        ped=dict(center=[mid,c,cz],length=PL,width=PW,height=h)
        sk=dict(plane="XZ",offset=c-W/2); pts=[[top+u, -(v['zp']-w)] for u,w in PROF]
      ped.update(operation='join',targets=[v['body']],name=f'Pedestal{i+1}')
      sk['name']=f'HookSk{i+1}'
      cmds+= [{"command":"solid.box","params":ped},
              {"command":"sketch.create","params":sk},
              {"command":"sketch.line","params":{"points":pts,"closed":True}},
              {"command":"sketch.finish","params":{}},
              {"command":"solid.extrude","params":{"distance":W,"operation":"join","targets":[v['body']],"name":f'Hook{i+1}'}}]
    json.dump({"commands":cmds},open(f"{S}/build/OpenDisplay_{k}_skadis_backplate_{'landscape' if o=='L' else 'portrait'}.json",'w'),indent=1)
