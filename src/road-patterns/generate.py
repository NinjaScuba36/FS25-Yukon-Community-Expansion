"""Road-local geometry. +s follows travel; +d points to the selected shoulder."""
import csv,json,math,random
from pathlib import Path
from xml.etree import ElementTree as E
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parent
GAME=Path.home()/"OneDrive/Documents/My Games/FarmingSimulator2025"
PRESETS={11:["blowdown_fan","snag_line","bucked_deck","windrow"],12:["switchback_spill","leaner","single_hazard","culvert_jam"],13:["culvert_jam","bridge_approach","criss_cross_pile"],15:["slide_path","cut_block_edge","bucked_deck"]}
def generate(name,seed,params):
    count,offset,run,angle,spread,mix=params
    rng=random.Random(seed)
    pair=lambda s: tuple(map(int,s.split(",")))
    n=rng.randint(*pair(count)); length=rng.uniform(*pair(run))
    species,weights=zip(*(s.split(":") for s in mix.split()))
    pieces=[]
    for i in range(n):
        tree=rng.choices(species,weights=list(map(int,weights)))[0]
        s=(i+rng.random())/n*length; d=rng.uniform(*pair(offset))
        a=int(angle)+rng.uniform(-int(spread),int(spread)); h=0
        size=rng.uniform(4,10); radius=rng.uniform(.13,.30); pitch=0; form="trunk"
        if name=="road_spanner": size=2*d+2; radius=.4
        if name=="leaner": pitch=rng.uniform(20,40) if i==0 else 90
        if name=="root_plate_and_pit":form="upturned_root_and_pit"
        if name=="bucked_deck":
            layer=i//5;s=length/2+(i%5)*.55;d=7+rng.uniform(-.12,.12)
            radius=.27;h=layer*.53;size=5.4
        if name=="limb_litter":size=rng.uniform(.45,1.8);radius=rng.uniform(.035,.085);form="limb"
        if name=="snag_line":pitch=90;form="standing"
        if name=="cut_block_edge":
            form=rng.choices(["stump","slash","standing"],[5,4,1])[0]
            if form=="stump":size=rng.uniform(.3,.8);pitch=90
            if form=="slash":size=rng.uniform(.7,3);radius=.09
            if form=="standing":pitch=90
        if name=="criss_cross_pile":
            layer=i%2;a+=90*layer;h=.46*layer;radius=.23
            s=4+(i//2)*.48 if layer else 3
            d=9 if layer else 9+(i//2)*.48;size=4.4
        if name=="single_hazard":size=(d-1)/abs(math.sin(math.radians(a)))
        rad=math.radians(a); reach=size*math.cos(math.radians(pitch))
        end_d=d+reach*math.sin(rad)
        if name not in ("road_spanner","culvert_jam","bridge_approach","slide_path","single_hazard"):
            shift=max(0,3+radius-min(d,end_d));d+=shift;end_d+=shift
        pieces.append(dict(species=tree,form=form,start=[round(s,3),round(d,3)],end=[round(s+reach*math.cos(rad),3),round(end_d,3)],length=round(size,3),radius=round(radius,3),baseLift=round(h,3),rise=round(size*math.sin(math.radians(pitch)),3),stage=5 if tree=="oak" else None))
    return dict(pattern=name,seed=seed,run=round(length,2),pieces=pieces)

def nearest(p):
    lo,hi=sorted([p["start"][1],p["end"][1]])
    return max(0,max(lo,-hi)-p["radius"])

def picture(scene):
    # Perspective geometry preview at driver eye height, looking along the shoulder.
    im=Image.new("RGB",(800,420),"#afc6d2");g=ImageDraw.Draw(im)
    g.rectangle((0,190,800,420),fill="#817a60")
    def project(s,d,y):
        depth=s+9
        return (int(330+420*(d-1)/depth),int(190+420*(2.1-y)/depth))
    g.polygon([project(s,d,0) for s,d in [(0,-4),(200,-4),(200,3),(0,3)]],fill="#555754")
    for p in sorted(scene["pieces"],key=lambda x:-x["start"][0]):
        s,d=p["start"];u,v=p["end"];y=p["baseLift"]+p["radius"]
        r=max(2,int(840*p["radius"]/(s+9)))
        col={"deadwood":"#8d8473","ravaged":"#665646","oak":"#59402b"}.get(p["species"],"#76674e")
        a=project(s,d,y);b=project(u,v,y+p["rise"])
        g.line((a,b),fill=col,width=r);g.ellipse((a[0]-r//2,a[1]-r//2,a[0]+r//2,a[1]+r//2),fill="#b79b71")
    g.text((14,12),scene["pattern"].replace("_"," ")+" | cab height 2.1 m | geometry preview",fill="black")
    im.save(ROOT/(scene["pattern"]+".png"))

def main():
    rows=list(csv.reader((ROOT/"patterns.csv").read_text().splitlines()[1:],delimiter=";"))
    bank=[generate(row[0],1000*i+j,row[1:]) for i,row in enumerate(rows,1) for j in range(4)]
    for row in rows:assert len({str(x["pieces"]) for x in bank if x["pattern"]==row[0]})==4
    (ROOT/"variants.json").write_text(json.dumps(bank,indent=1))
    reports=[]
    for slot,names in PRESETS.items():
        save=GAME/f"savegame{slot}"; flag=E.parse(save/"yukonWindfall.xml").getroot()
        scenes=[next(x for x in bank if x["pattern"]==name and x["seed"]%4==slot%4) for name in names]
        with Image.open(save/"terrain.heightmap.png") as im: grid=im.size
        reports.append(dict(save=slot,heightmap=grid,spawnedTotal=int(flag.get("spawnedTotal")),splitShapeBytes=(save/"splitShapes.gmss").stat().st_size,proposals=[dict(pattern=x["pattern"],seed=x["seed"],count=len(x["pieces"]),closestCentrelineM=round(min(map(nearest,x["pieces"])),3),flag=f"roadPatterns01_{slot}_{x['seed']}") for x in scenes],candidatePieces=sum(len(x["pieces"]) for x in scenes),approved=0,blocked="Road-local only. Verify route alternatives, actual surface width, dealer, POI and rail exclusions, terrain endpoints and current log count before merging. Single hazards default to verge only at merge."))
    (ROOT/"dry-run.json").write_text(json.dumps(reports,indent=2))
    for name in ("bucked_deck","snag_line","blowdown_fan"):picture(next(x for x in bank if x["pattern"]==name))
if __name__=="__main__":main()
