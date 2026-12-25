"""Check the Atom N6 Rev 14 assembly. Run from enclosure/facet with assertions enabled."""
from facet import *
import csv, itertools, hashlib
if not __debug__:
 raise RuntimeError('Run without -O so the fit assertions remain active.')
p=ModelParameters()
parts,other=build_model(p); a={**parts,**other}
rev=cq.importers.importStep('assembly.step').val()
assert len(rev.Solids())==len(a) and rev.isValid()
assert abs(rev.Volume()-sum(obj.Volume() for obj in a.values()))<.01
sizes=rev.BoundingBox()
assert all(abs(x-y)<.001 for x,y in zip((sizes.xlen,sizes.ylen,sizes.zlen),(64,43,28.6)))
for name,solid in parts.items():
 printed=cq.importers.importStep(name+'.step').val()
 assert printed.isValid() and len(printed.Solids())==1
 assert abs(printed.Volume()-solid.Volume())<.01 and abs(printed.BoundingBox().zmin)<.001
def dist(a,b):
 return a.distance(b)
cache={}
def bb(a):
 if a not in cache:cache[a]=a.BoundingBox()
 return cache[a]
def low(a,b):
 r=bb(a);s=bb(b)
 return sum(max(0,getattr(r,z+'min')-getattr(s,z+'max'),getattr(s,z+'min')-getattr(r,z+'max'))**2 for z in 'xyz')**.5
err=[]
def collide(k,l,u,v):
 vol=u.intersect(v).Volume()
 if vol>1e-5:err.append([k,l,vol]);print('Collision',k,l,vol,flush=True)
for (k,u),(l,v) in itertools.combinations(a.items(),2):
 if low(u,v)<1e-5:collide(k,l,u,v)
pcb=box(0,0,55.8,35,6.6,8.2,1.925).fuse(box(-28.4,0,1.4,12.7,6.6,8.2)).clean()
for x,y in holes:pcb=pcb.cut(disk(x,y,.90,6,9))
for k,u in a.items():
 if low(pcb,u)<1e-5:collide(k,'board',u,pcb)
def components():
 with open('envelopes.csv',newline='') as f:
  records=list(csv.DictReader(f))
 assert len(records)==186 and sum(row['side']=='Top' for row in records)==96
 for r in records:
  x,X,y,Y,z,Z=(float(r[key]) for key in ('xmin','xmax','ymin','ymax','zmin','zmax'))
  assert x<X and y<Y and z<Z
  yield r['ref'],box((x+X)/2-127.9,(y+Y)/2+111.43,X-x,Y-y,z+p.board_z,Z+p.board_z)
c=dict(components())
assert len(c)==186 and not set(c).intersection({'U7','C50','U14','R21','R23','LED1'})
assert {'U2','U3','U4','U17','U28','CN2','USBC1','J1','J2','SW1','SW2'} <= set(c)
for ref,x,y in [('U17',p.indicator_x,p.indicator_y),('SW1',-8.78,8.22),('SW2',-8.78,-8.22)]:
 bounds=bb(c[ref])
 assert abs((bounds.xmin+bounds.xmax)/2-x)<.001
 assert abs((bounds.ymin+bounds.ymax)/2-y)<.001
# Nominal optical path only. There is no claim about viewing angle or brightness.
sight=disk(p.indicator_x,p.indicator_y,.80,bb(c['U17']).zmax+.001,p.lid_top+1.)
for k,u in {**a,**c}.items():
 if k!='U17' and low(u,sight)<1e-5:collide(k,'U17 viewing path',u,sight)
assert rev.intersect(sight).Volume()<1e-6
assert a['fan-envelope'].distance(sight)>.50
assert p.fan_x-p.frame/2-p.indicator_x-p.indicator_radius>.4
rows=[]
for k,u in a.items():
 md=1e4;mk=''
 for l,v in sorted(c.items(),key=lambda item:low(u,item[1])):
  d=low(u,v)
  if d>md+1e-6:break
  if d<1e-6:collide(k,l,u,v)
  if k=='bondline' and l=='U2':continue
  d=dist(u,v)
  if d<md:md=d;mk=l
 print(k,mk,round(md,4),flush=True);rows.append([k,mk,round(md,4)])
assert dist(c['U2'],a['bondline'])<.0001
for x,y in fasteners(p):
 collide('fan','pin bore',a['fan-envelope'],disk(x,y,1.44,16,26))
for x,y in holes:
 for k in ('face','tray','lid'):collide(k,'M1.6 passage',a[k],disk(x,y,1.049,-1,27))
cap=disk(p.fan_x,0,p.cutout/2,27.0,27.5)
op=(cap.Volume()-cap.intersect(a['lid']).Volume())/.5
print('Aperture, clear intake, lateral, mm2',cap.Volume()*2,op,20*2.8*5.38)
l=parts['lid']
for y in [8.22,-8.22]:
 assert l.intersect(disk(-8.78,y,.60,10.69,10.999)).Volume()<1e-7
 assert l.intersect(disk(-8.78,y,.60,11,11.1)).Volume()>.1
 assert dist(l.intersect(box(-12.3,y,.75,1.,15,19)),a['face'])>.44
for x,y in holes:
 collide('tray','M1.6 head',a['tray'],disk(x,y,1.89,0,1.70))
 collide('lid','M1.6 sliding nut',a['lid'],box(x,y-math.copysign(1.5,y),3.2,3.0,24.96,26.32))
items=[{'name': 'J1 exterior flex insertion corridor', 'bounds_mm': [[27.05, -10.875, 8.9], [42, 0.675, 9.24]]}, {'name': 'J1 latch and vertical service opening', 'bounds_mm': [[21, -12.65, 10.2], [27.25, 2.45, 19]]}, {'name': 'J2 exterior flex insertion corridor', 'bounds_mm': [[27, -10.9, 5.38], [42, 9.52, 5.72]]}, {'name': 'USB plug shoulder', 'bounds_mm': [[-54.55, -6.75, 6.08], [-29.55, 6.75, 13.58]]}, {'name': 'Battery plug', 'bounds_mm': [[-21.36, 15.54, 7.69], [-12.36, 31.99, 14.19]]}, {'name': 'LCD latch', 'bounds_mm': [[20.76, -12.74, -1], [27.14, 11.36, 4.5]]}]
access=[]
for g,ref in zip(items,['J1','J1','J2','USBC1','CN2','J2']):
 (x,y,z),(X,Y,Z)=g['bounds_mm'];tool=box((x+X)/2,(y+Y)/2,X-x,Y-y,z,Z)
 # J1 is serviced with the entire upper assembly lifted away.
 servicing=g['name'].startswith('J1 latch')
 fitted={'tray':parts['tray']} if servicing else a
 for n,obj in c.items():
  if n!=ref and low(obj,tool)<.001:collide(g['name'],n,tool,obj)
 gap=min(dist(obj,tool)for obj in fitted.values()if low(obj,tool)<4)
 assert gap>.01,(g['name'],gap)
 print(g['name'],round(gap,4),'open case' if servicing else 'closed',flush=True)
 access.append([g['name'],g['bounds_mm'],round(gap,4),'upper parts removed' if servicing else 'assembled'])
assert not err,err
inputs=['envelopes.csv','facet.py','verify.py','dimensions.json','tray.step','face.step','lid.step','assembly.step']
report=dict(
 revision='Atom N6 prototype / datasheet Rev 14',
 boxes=len(c), top=96, bottom=90, parts=len(a), port_gauges=access,
 common_volume_flags=err, intake_open_mm2=round(op,2),slot_area_mm2=round(20*2.8*5.38,2),
 minimum_gaps_mm=rows, indicator='U17', verified_sight_diameter_mm=1.6,
 sight_to_fan_mm=round(a['fan-envelope'].distance(sight),4),
 housing_to_aperture_xy_mm=round(p.fan_x-p.frame/2-p.indicator_x-p.indicator_radius,4),
 exception='Intended U2 bond excluded from gap ranking',
 method='Nominal KiCad mesh bounding boxes and stepped PCB profile at 1.6 mm. Static gauges only. No tolerance stack, dynamic cable bends or optical performance test.',
 sha256={f:hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in inputs})
Path('fit.json').write_text(json.dumps(report,indent=2)+'\n')
