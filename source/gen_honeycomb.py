"""Honeycomb Storage Wall (HSW) versions of the OpenDisplay rear shells.
Writes one solidcraft-cli script per kit/orientation into ./build. Run:
  python3 gen_honeycomb.py && for f in build/*.json; do solidcraft-cli run $f --out out/$(basename $f .json).step --out out/$(basename $f .json).3mf; done
HSW: 20 mm AF cells, 23.6 mm between rows, 40.88 mm along a row, flat on top; bore widens 20->22 at 5.1-6 mm deep.
Outward is -Z. zin: inner flat face (print bed). zp: furthest outward feature = plane that sits on the wall."""
import json,math,os
HERE=os.path.dirname(os.path.abspath(__file__))
AF=19.7; H=AF/2; R=AF/math.sqrt(3)     # plug across flats (0.3 clearance), half, circumradius
IN=16.5/2                               # hollow: 1.6 mm walls
LEN=7.5                                 # plug length into the 8 mm wall
SL=4.5; SW=1.0                          # slit offset from centre / width: frees the top flat as a snap tab
BUMP=0.4
kits={
 '7.3':dict(stp='seeed_7.3_rear_shell_332000205.stp', body='7-3_BACK_V1', zin=-46.56637, zp=-51.42337,
   L=[(-44.69,-51.0),(37.07,-51.0)], P=[(-56.0,-56.68),(-56.0,25.08)]),
 '4.26':dict(stp='seeed_4.26_rear_shell_332000199.stp', body='4-26_BACK', zin=-46.662746, zp=-59.75,
   L=[(-44.53,-21.0),(37.23,-21.0)], P=[(-48.0,-20.94),(-48.0,19.94)]),
}
def hexpts(cx,cy,h,o):
    r=h*2/math.sqrt(3)
    p=[(r,0),(r/2,h),(-r/2,h),(-r,0),(-r/2,-h),(r/2,-h)]      # flats face +-Y (landscape, up=-Y)
    if o=='P': p=[(y,x) for x,y in p]                          # flats face +-X (portrait, up=-X)
    return [[cx+x,cy+y] for x,y in p]
os.makedirs(HERE+'/build',exist_ok=True)
for k,v in kits.items():
  for o in 'LP':
    B=[v['body']]
    cmds=[{"command":"file.insert_step","params":{"path":HERE+'/'+v['stp'],"name":"Rear"}}]
    zs=v['zin']-0.6; zp=v['zp']; zt=zp-LEN
    for i,(cx,cy) in enumerate(v[o]):
      n=i+1
      cmds+=[{"command":"sketch.create","params":{"plane":"XY","offset":zt,"name":f"PlugSk{n}"}},
             {"command":"sketch.line","params":{"points":hexpts(cx,cy,H,o),"closed":True}},
             {"command":"sketch.finish","params":{}},
             {"command":"solid.extrude","params":{"distance":zs-zt,"operation":"join","targets":B,"name":f"Plug{n}"}},
             {"command":"sketch.create","params":{"plane":"XY","offset":zt,"name":f"BoreSk{n}"}},
             {"command":"sketch.line","params":{"points":hexpts(cx,cy,IN,o),"closed":True}},
             {"command":"sketch.finish","params":{}},
             {"command":"solid.extrude","params":{"distance":LEN,"operation":"cut","targets":B,"name":f"Bore{n}"}}]
      for s in (-1,1):
        if o=='L': box=dict(center=[cx+s*SL,cy-H+0.85,(zt+zp)/2-0.05],length=SW,width=2.7,height=LEN+0.1)
        else:      box=dict(center=[cx-H+0.85,cy+s*SL,(zt+zp)/2-0.05],length=2.7,width=SW,height=LEN+0.1)
        box.update(operation='cut',targets=B,name=f"Slit{n}{'ab'[s>0]}")
        cmds.append({"command":"solid.box","params":box})
      prof=[(0.2,4.9),(-BUMP,5.5),(-BUMP,6.0),(0.2,7.0)]      # (radial into wall +, depth from seat)
      if o=='L':
        sk=dict(plane="YZ",offset=cx-3.5); pts=[[cy-H+r, zp-a] for r,a in prof]
      else:
        sk=dict(plane="XZ",offset=cy-3.5); pts=[[cx-H+r, -(zp-a)] for r,a in prof]
      sk['name']=f"SnapSk{n}"
      cmds+=[{"command":"sketch.create","params":sk},
             {"command":"sketch.line","params":{"points":pts,"closed":True}},
             {"command":"sketch.finish","params":{}},
             {"command":"solid.extrude","params":{"distance":7.0,"operation":"join","targets":B,"name":f"Snap{n}"}}]
    name={'L':'landscape','P':'portrait'}[o]
    json.dump({"commands":cmds},open(f"{HERE}/build/OpenDisplay_{k}_honeycomb_backplate_{name}.json",'w'),indent=1)
