"""Coulomb Atom N6 • Facet 3010. Millimetres. Origin on table under mount rectangle centre.
X points toward both ribbons, Y toward the battery. Requires CadQuery 2.8.
"""
import cadquery as cq, math, json
from pathlib import Path
from dataclasses import dataclass,asdict

@dataclass(frozen=True)
class ModelParameters:
    width:float=64
    depth:float=43
    height:float=16.0
    # U17 is the populated RGB indicator. Origin is the mounting rectangle centre.
    indicator_x:float=-8.428
    indicator_y:float=-.015
    indicator_radius:float=.95
    fan_x:float=8.0
    frame:float=30.
    pitch:float=25.
    fan_h:float=10.
    fan_bore:float=2.9
    lid_top:float=28.6
    cutout:float=26.0
    roof:float=1.55
    floor:float=2
    wall:float=1.8
    board_z:float=6.6
    pcb:float=1.6
    bore:float=2.10
    nut_flats:float=3.48
    nut_depth:float=1.74
    head_recess:float=1.7
    spring:float=1.20
    contact_z:float=11.
    stop_gap:float=.45
    seam_z:float=7.4
    build_area:float=100.

holes=[(x,y) for x in [-25.975,25.975] for y in [-15.575,15.575]]
def feature_manifest(p):
    return dict(hole_centres=holes,switch_centres=[[-8.78,8.22],[-8.78,-8.22]],
                camera_width=16.3,lcd_main_width=26.5,fan_center=[p.fan_x,0], fan_pitch=p.pitch, rear_slots=9,
                microphone=[17.12,-4.12],status_led=[p.indicator_x,p.indicator_y],indicator_ref='U17',battery_axis_x=-16.86)
def box(x,y,w,h,z,Z,r=0):
    v=cq.Workplane('XY',origin=(x,y,z)).box(w,h,Z-z,centered=(True,True,False))
    return (v.edges('|Z').fillet(r) if r else v).val()
def disk(x,y,r,z,Z):return cq.Solid.makeCylinder(r,Z-z,(x,y,z))
def cone(x,y,r,R,z,Z):return cq.Solid.makeCone(r,R,Z-z,(x,y,z))
def hull(p,g,z,Z):
    x=p.width/2-g;y=p.depth/2-g
    d=5.8-(2-math.sqrt(2))*g
    pts=[(x-d,y),(-x+d,y),(-x,y-d),(-x,-y+d),(-x+d,-y),(x-d,-y),(x,-y+d),(x,y-d)]
    return cq.Workplane('XY',origin=(0,0,z)).polyline(pts).close().extrude(Z-z).edges('|Z').fillet(2.3-g*.7)
def shell(p=ModelParameters()):
    t=p.height;f=p.floor;b=t-p.roof;s=p.seam_z;z=p.board_z
    a=hull(p,0,0,s).faces('<Z').edges().chamfer(.55).faces('>Z').edges().chamfer(.28).val().cut(hull(p,p.wall,f,s+1).val())
    l=hull(p,0,s,t).faces('>Z').edges().chamfer(.23).faces('<Z').edges().chamfer(.28).val().cut(hull(p,p.wall,s-1,b).val())
    # Port entries reach the split line. Recess the battery shoulder into the deck.
    a=a.cut(box(-32,0,8,15.4,4.9,10)).cut(box(-16.86,21,11.2,6,6.55,10))
    l=l.cut(box(-32,0,8,15.4,3,b+.01)).cut(box(-16.86,21,11.2,6,3,b+.02))
    l=l.cut(box(-16.86,18.9,11.2,7.8,12,14.88))
    # Right-hand edge is open between the service windows.
    for x,y,w,h,r in [(29.25,-5.1,7.6,16.3,.48)]:
        l=l.cut(box(x,y,w,h,4,t+2,r))
    l=l.cut(box(32,1,7,25.8,4,b+.01)).cut(disk(p.indicator_x,p.indicator_y,p.indicator_radius,b-1,t+1))
    a=a.cut(box(30,-.1,20.2,26.5,-1,s+1,.52))
    # Debug and accessory access, then a graduated grille below the processor.
    a=a.cut(box(-17,13.2,11,7,-1,f+1,1.25)).cut(box(5.9,-9.9,13,6,-1,f+1,1.25))
    for i in range(-4,5):
        a=a.cut(box(-2.7+3.0*i,1.6,1.58,15-abs(i)*1.6,-1,f+1,.77))
    for x,y in holes:
        a=a.fuse(cone(x,y,2.85,1.70,f-.15,4)).fuse(disk(x,y,1.70,3.99,z))
        l=l.fuse(cone(x,y,1.70,2.50,b-2,b+.1)).fuse(disk(x,y,1.70,z+p.pcb,b-1.99))
        # Nut collars locally round off the edges of the underside opening.
        a=a.fuse(disk(x,y,2.85,0,f+.04))
        pilot=disk(x,y,p.bore/2,-1,t+1)
        a=a.cut(disk(x,y,2.08,-.5,p.head_recess)).cut(pilot)
        l=l.cut(pilot)
    a=a.cut(box(30,0,19,26.32,-1,5,.6))
    for y in [-8.22,8.22]:
        l=l.cut(box(-9.24,y,4.7,3.75,b-1,t+1,1.6))
    # C+ insert grows from the inner deck. No loose island or separate adhesive.
    def mark(z0,z1,delta):
        x=-18.8
        ring=disk(x,0,4.40+delta,z0,z1).cut(disk(x,0,2.88-delta,z0-.2,z1+.2))
        wedge=cq.Workplane("XY",origin=(0,0,z0-.2)).polyline([(x+delta*1.35,0),(x+9+delta*1.35,14.2),(x+9+delta*1.35,-14.2)]).close().extrude(z1-z0+.4).val()
        return ring.cut(wedge).fuse(box(x+3.76,0,4.05+2*delta,1.38+2*delta,z0,z1,.27)).fuse(box(x+3.76,0,1.38+2*delta,4.05+2*delta,z0,z1,.27))
    l=l.fuse(disk(-18.8,0,4.94,t-.05,26.05)).fuse(mark(26.,p.lid_top-.25,0))
    # Both banks discharge sideways. Keep slots clear of the original ports and standoffs.
    for side in (-1,1):
        for i in range(8 if side>0 else 12):
            X=18.1-i*3.90
            l=l.cut(box(X,side*20.6,2.8,4,8.42,13.80))
    # The motor housing seats on the deck. Four locating spigots engage its bores.
    l=l.cut(disk(p.fan_x,0,p.cutout/2,b-1,t+1))
    for X,Y in fasteners(p):
        l=l.fuse(disk(X,Y,1.14,t-.1,t+2.25)).fuse(cone(X,Y,1.14,.90,t+2.24,t+2.60))
    # Open-air tie bridge behind frame for the lead, plus an edge notch in the hood.
    l=l.fuse(box(15,-17.37,7.5,2.40,t-.1,t+3.15,.28).cut(box(15,-17.37,3.6,3.2,t-.2,t+1.65)))
    return a.clean(),l.clean(),mark

def fasteners(p):
    return [(p.fan_x+i*p.pitch/2,j*p.pitch/2) for i in (-1,1) for j in (-1,1)]
def hexprism(x,y,af,z,Z):
    return cq.Workplane('XY',origin=(x,y,z)).polygon(6,af*2/math.sqrt(3)).extrude(Z-z).val()
def nut(x,y,af,z,Z):
    return hexprism(x,y,af,z,Z).rotate((x,y,0),(x,y,1),90)
def build_model(p=ModelParameters()):
    tray,face,mark=shell(p)
    x=p.fan_x;t=p.height;z=t+p.fan_h;top=p.lid_top;ceiling=top-2.
    cap=hull(p,0,t,top).faces('>Z').edges().chamfer(1.25).faces('<Z').edges().chamfer(.24).val().cut(hull(p,p.wall,t-1,ceiling).val())
    cap=cap.cut(box(15,-20.5,4.9,4,t-1,t+2.5,.45))
    cap=cap.cut(mark(ceiling-.2,top+.5,.31)).cut(disk(p.indicator_x,p.indicator_y,p.indicator_radius,ceiling-.3,top+.3))
    # Annular skirt keeps the intake separate from return air. Flush slanted grille.
    cap=cap.fuse(disk(x,0,14.82,z+.24,ceiling+.02).cut(disk(x,0,13.52,z,ceiling+.1)))
    for i in range(-3,4):
        yy=i*3.80;lng=26.1
        if abs(i)==3:lng=9.25
        if abs(i)==2:lng=19.4
        if abs(i)==1:lng=24.6
        slot=box(x,yy,lng,2.75,ceiling-1,top+1,1.37).rotate((x,0,0),(x,0,1),-32)
        cap=cap.cut(slot)
    fan=box(x,0,p.frame,p.frame,t,z)
    for X,Y in fasteners(p):fan=fan.cut(disk(X,Y,p.fan_bore/2,t-.3,z+.1))
    # Top flexures with long tapered plungers and independent stops at the deck.
    for y in [8.22,-8.22]:
        cap=cap.cut(box(-13.20,y,13.16,5.1,ceiling-.1,top+.2,1.62))
        cap=cap.fuse(box(-14.42,y,14.35,3.67,top-p.spring,top,1.56))
        cap=cap.fuse(cone(-8.78,y,.82,1.43,p.contact_z,top-p.spring+.05))
        cap=cap.fuse(box(-11.89,y,2.39,2.65,t+p.stop_gap,top-p.spring+.03,.55))
        # Two tactile bars on USER, one on RESET, recessed.
        for dx in ([-.9,.9] if y<0 else [0.]):
            cap=cap.cut(box(-10.+dx,y,.72,2.18,top-.36,top+.2,.34))
    bolts=[];nuts=[]
    for X,Y in holes:
        post=disk(X,Y,2.55,t,ceiling+.05)
        post=post.cut(disk(X,Y,1.05,t-.1,ceiling+.01))
        cap=cap.fuse(post).cut(disk(X,Y,1.05,t-.1,top-1.0))
        bottom=ceiling-p.nut_depth
        cap=cap.cut(nut(X,Y,p.nut_flats,bottom,ceiling)).cut(box(X,Y-math.copysign(2.4,Y),p.nut_flats,4.8,bottom,ceiling))
        bolts.append(disk(X,Y,.80,p.head_recess,p.head_recess+25).fuse(disk(X,Y,1.77,.32,p.head_recess)))
        nuts.append(nut(X,Y,3.2,bottom,bottom+1.3).cut(disk(X,Y,.823,24,27)))
    # Optional 10 x 10 x 4 mm straight fin sink, with separate insulating bondline.
    tx=136.875-127.90;ty=111.43-111.445;tz=p.board_z+2.58806
    film=box(tx,ty,10,10,tz,tz+.20)
    sink=box(tx,ty,10,10,tz+.20,tz+1)
    for i in range(6):
        sink=sink.fuse(box(tx,ty-4.75+i*1.9,10,.50,tz+.99,tz+4.2))
    shell_parts={'tray':tray,'face':face,'lid':cap.clean()}
    other={'fan-envelope':fan,'bondline':film,'sink':sink.clean()}
    for i in range(4):
        other['case-bolt-'+str(i)]=bolts[i];other['case-nut-'+str(i)]=nuts[i]
    return shell_parts,other

def export(out=Path('.'),p=ModelParameters()):
    out.mkdir(exist_ok=True)
    parts,other=build_model(p)
    rpt={'units':'mm, mm2 and mm3','design_parameter':asdict(p),'features':feature_manifest(p),'geometry':{}}
    asm=cq.Assembly(name='Facet-3010-fit')
    for name,solid in {**parts,**other}.items():
        print(name,len(solid.Solids()),solid.isValid(),round(solid.Volume(),3),flush=True)
        if len(solid.Solids())!=1:
            for v in solid.Solids():print(name, v.Center(),v.Volume())
        assert solid.isValid() and len(solid.Solids())==1 and solid.Volume()>0,name
        asm.add(solid,name=name,color=cq.Color('#ff492d' if name=='face' else '#9fa8b3' if name=='sink' or name.startswith('fan-bolt') else '#252631'))
        if name not in parts:continue
        v=solid
        if name=='face':v=v.translate((0,0,-p.seam_z))
        if name=='lid':
            v=v.rotate((0,0,0),(1,0,0),180).translate((0,0,v.BoundingBox().zmax))
        v.exportStep(str(out/(name+'.step')))
        a=cq.importers.importStep(str(out/(name+'.step'))).val()
        bb=a.BoundingBox()
        assert a.isValid() and len(a.Solids())==1 and abs(v.Volume()-a.Volume())<.01
        assert abs(bb.zmin)<.001 and max(bb.xlen,bb.ylen)<p.build_area
        rpt['geometry'][name]=dict(volume=round(a.Volume(),3),area=round(a.Area(),3),size=[round(n,3) for n in (bb.xlen,bb.ylen,bb.zlen)])
    asm.export(str(out/'assembly.step'))
    (out/'dimensions.json').write_text(json.dumps(rpt,indent=2)+'\n')
    return parts,other
if __name__=='__main__':export()
