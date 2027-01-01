"""Materialize the reviewed layout manifest against the current save, retaining other XML records."""
from generate import GAME,ROOT
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as E
from PIL import Image
import json,re,shutil,math
out=ROOT/"four-map-build"
for entry in json.loads((out/"placements.json").read_text()):
    slot=entry["slot"];folder="savegame"+str(slot);target=out/folder
    old=E.parse(target/"placeables.xml")
    ids={n.get("uniqueId"):n for n in old.getroot() if n.get("modName")=="FS25_YukonRoadPatternsQA"}
    assert len(ids)==len(entry["placements"])
    live=GAME/folder
    mod="FS25_YukonRoadPatternsQA"
    dem=Image.open(live/"terrain.heightmap.png")
    with ZipFile(GAME/"mods"/(entry["map"]+".zip")) as z:
        candidates=sorted((k for k in z.namelist() if k.endswith(".i3d")),key=lambda k:("map" not in Path(k).stem.lower(),len(k)))
        for k in candidates:
            match=re.search(rb"<TerrainTransformGroup[^>]*",z.read(k))
            if match:break
        scale=float(re.search(rb'heightScale="([^"]+)',match[0])[1])
    places=E.parse(live/"placeables.xml")
    for uid,n in ids.items():
        if places.find("placeable[@uniqueId='%s']"%uid) is not None:continue
        x,_,z=map(float,n.get("position").split())
        y=dem.getpixel((round(x+(dem.width-1)/2),round(z+(dem.height-1)/2)))*scale/65535
        n.set("position",f"{x:.3f} {y:.3f} {z:.3f}")
        places.getroot().append(n)
    career=E.parse(live/"careerSavegame.xml");mods=next(p for p in career.iter() if p.find("mod") is not None)
    if mods.find("mod[@modName='%s']"%mod) is None:E.SubElement(mods,"mod",modName=mod,title="Yukon Road Patterns QA",version="0.1.0.0",required="true",fileHash="")
    for doc,file in ((places,"placeables.xml"),(career,"careerSavegame.xml")):doc.write(target/file,encoding="utf-8",xml_declaration=True)
shutil.copy2(ROOT/"FS25_YukonRoadPatternsQA.zip",out/"mods")
