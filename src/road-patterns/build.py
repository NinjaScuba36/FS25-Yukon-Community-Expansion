"""Package 60 independently placeable road patterns. Does not install into any save."""
import json, math, struct, sys, tempfile, subprocess
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from xml.etree import ElementTree as E
from PIL import Image
from generate import ROOT
sys.path.insert(0,str(ROOT.parent/"codex-drilling"))
from model import Model,add,xml
GAME=Path("F:/Program Files (x86)/Steam/steamapps/common/Farming Simulator 25")
bank=json.loads((ROOT/"variants.json").read_text())
def woodmesh():
    m=Model();base=m.node(m.scene,"trunk")
    # Axis is local +Z. Irregular taper, branch collars and exposed split end.
    rings=[]
    for z,r in ((0,1),(.12,.96),(.56,.82),(.94,.68),(1,.62)):
        ring=[]
        for i in range(14):
            a=math.tau*i/14
            radius=r*(1+.07*math.sin(5*a+z))
            ring.append((radius*math.cos(a),radius*math.sin(a),z))
        rings.append(ring)
    for lo,hi in zip(rings,rings[1:]):
        for i in range(14):
            j=(i+1)%14;a=math.tau*(i+.5)/14
            m.batches[base,"rock"].append(((math.cos(a),math.sin(a),0),[lo[i],lo[j],hi[j],hi[i]]))
    for ring,normal in ((rings[0][::-1],(0,0,-1)),(rings[-1],(0,0,1))):
        m.batches[base,"yellow"].append((normal,ring))
    data,_=m.finish()
    r=E.fromstring(data);r.remove(r.find("Files"));mats=r.find("Materials");mats.clear()
    add(mats,"Material",name="weatheredBark",materialId=m.ids["rock"],diffuseColor=".22 .16 .11 1",specularColor=".09 .10 .08")
    add(mats,"Material",name="endGrain",materialId=m.ids["yellow"],diffuseColor=".48 .34 .19 1")
    return xml(r)
def scene_model(s):
    r=E.Element("i3D",name=s["pattern"],version="1.6");files=add(r,"Files")
    refs={}
    root=add(add(r,"Scene"),"TransformGroup",name="roadScene",nodeId=1)
    group=add(root,"TransformGroup",name="pieces",nodeId=2)
    rows=[]
    for i,p in enumerate(s["pieces"]):
        x,z=p["start"][1],p["start"][0];ex,ez=p["end"][1],p["end"][0]
        dx,dz=ex-x,ez-z
        pitch=math.degrees(math.atan2(p["rise"],math.hypot(dx,dz)))
        n=add(group,"TransformGroup",name=f"piece{i+1}",nodeId=3+3*i,translation=f"{x} {p['baseLift']+p['radius']} {z}",rotation=f"{-pitch} {math.degrees(math.atan2(dx,dz))} 0")
        ref="../trunk.i3d";scale=f"{p['radius']} {p['radius']} {p['length']}";rot="0 0 0"
        if pitch>=89 and p["form"]!="stump":
            species=p["species"]
            ref={"deadwood":"deadwood/deadwood","ravaged":"treesRavaged/treesRavaged","oak":"oak/oak_stage05","aspen":"aspen/aspen_stage05","lodgepolePine":"lodgepolePine/lodgepolePine_stage03"}[species]
            ref="$data/maps/trees/"+ref+".i3d";scale="1 1 1";rot="90 0 0"
        if ref not in refs:
            refs[ref]=len(refs)+1;add(files,"File",filename=ref,fileId=refs[ref])
        add(n,"ReferenceNode",name="timber",nodeId=4+3*i,referenceId=refs[ref],scale=scale,rotation=rot)
        if p["form"]=="upturned_root_and_pit":
            add(n,"ReferenceNode",name="rootPlate",nodeId=5+3*i,referenceId=refs[ref],scale="1.15 1.05 .38")
        rows.append('{ex=%s,ez=%s,r=%s,rise=%s,lift=%s,length=%s,species="%s"}'%(ex,ez,p["radius"],p["rise"],p["baseLift"],p["length"],p["species"]))
    return xml(r),rows
def main():
    dest=ROOT/"FS25_YukonRoadPatternsQA.zip"
    data=["RoadPatternData={}"]
    desc=E.fromstring('<modDesc descVersion="106"><author>Yukon Community Expansion</author><version>0.1.0.0</version><title><en>Yukon Road Patterns QA</en></title><description><en>Roadside scenes for isolated placement tests. Deck and windrow timber remains after selling the marker.</en></description><iconFilename>icon.dds</iconFilename><multiplayer supported="false"/><extraSourceFiles><sourceFile filename="patterns.lua"/></extraSourceFiles><placeableSpecializations><specialization name="roadPattern" className="RoadPattern" filename="RoadPattern.lua"/></placeableSpecializations><placeableTypes><type name="roadScene" parent="simplePlaceable" filename="$dataS/scripts/placeables/Placeable.lua"><specialization name="roadPattern"/></type></placeableTypes><storeItems/></modDesc>')
    with ZipFile(dest,"w",ZIP_DEFLATED) as out,tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp); model=d/"trunk.i3d";model.write_bytes(woodmesh());target=d/"bin"/model.name;target.parent.mkdir()
        subprocess.run([ROOT.parent/"claude-build/tools/i3dConverter.exe","-in",model,"-out",target,"-gamePath",str(GAME)+"/"],check=True,capture_output=True)
        out.write(target,model.name);out.write(str(target)+".shapes",model.name+".shapes")
        picture=d/"icon.dds";Image.open(ROOT/"blowdown_fan.png").resize((512,512)).save(picture);out.write(picture,picture.name)
        out.write(ROOT/"RoadPattern.lua","RoadPattern.lua")
        for s in bank:
            key=s["pattern"]+"_"+str(s["seed"]);path="scenes/"+key
            geometry,rows=scene_model(s);out.writestr(path+".i3d",geometry)
            physical=s["pattern"] in ("bucked_deck","windrow")
            data.append('RoadPatternData["%s"]={harvestable=%s,pieces={%s}}'%(key,str(physical).lower(),",".join(rows)))
            cfg=E.fromstring('<placeable type="roadScene"><storeData><name/><image>icon.dds</image><price>100</price><dailyUpkeep>0</dailyUpkeep><brand>NONE</brand><species>PLACEABLE</species><category>decoration</category><brush><type>placeable</type><category>decoration</category><tab>decoration</tab></brush></storeData><base><filename/><canBeDeleted>true</canBeDeleted></base></placeable>')
            cfg.find("base/filename").text=path+".i3d";cfg.find("storeData/name").text=s["pattern"].replace("_"," ").title()+" "+str(s["seed"])
            out.writestr(path+".xml",xml(cfg));add(desc.find("storeItems"),"storeItem",xmlFilename=path+".xml")
        out.writestr("patterns.lua","\n".join(data));out.writestr("modDesc.xml",xml(desc))
    with ZipFile(dest) as z:
        assert z.testzip() is None
        for item in desc.find("storeItems"):
            cfg=E.fromstring(z.read(item.get("xmlFilename")));r=E.fromstring(z.read(cfg.findtext("base/filename")))
            for f in r.find("Files"):
                name=f.get("filename")
                if name.startswith("$data/"):assert (GAME/name[1:]).exists(),name
    print(dest,len(bank))
if __name__=="__main__":main()

