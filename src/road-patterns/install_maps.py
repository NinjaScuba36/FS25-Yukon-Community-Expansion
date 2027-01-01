from pathlib import Path
from datetime import datetime
from xml.etree import ElementTree as E
from generate import GAME,ROOT
from zipfile import ZipFile
import shutil,hashlib,os,subprocess
build=ROOT/"four-map-build";mod="FS25_YukonRoadPatternsQA"
backup=ROOT/"backups"/datetime.now().strftime("%Y%m%d-%H%M%S")
jobs=[(build/"mods"/(mod+".zip"),GAME/"mods"/(mod+".zip"))]
seen=set()
for slot in (11,12,13,15):
    for name in ("placeables.xml","careerSavegame.xml"):
        rel=Path(f"savegame{slot}")/name
        src,dst=build/rel,GAME/rel
        current=E.parse(dst);updated=E.parse(src)
        for p in updated.iter():
            for n in list(p):
                if n.get("modName")==mod:
                    if name=="placeables.xml":
                        assert n.get("uniqueId") not in seen;seen.add(n.get("uniqueId"))
                    p.remove(n)
        assert E.tostring(updated.getroot())==E.tostring(current.getroot()),rel
        jobs.append((src,dst))
assert len(seen)==60
backup.mkdir(parents=True)
existing={}
for src,dst in jobs:
    if dst.exists():
        b=backup/dst.relative_to(GAME);b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(dst,b)
        existing[dst]=b
written=[]
try:
    for src,dst in jobs:
        tmp=dst.with_suffix(dst.suffix+".roadinstall")
        if tmp.exists():raise FileExistsError(tmp)
        shutil.copy2(src,tmp)
        if dst in existing:assert dst.read_bytes()==existing[dst].read_bytes(),dst
        else:assert not dst.exists()
        os.replace(tmp,dst);written.append(dst)
        assert dst.read_bytes()==src.read_bytes()
except BaseException:
    for dst in reversed(written):
        if dst in existing:shutil.copy2(existing[dst],dst)
        else:dst.unlink()
    raise
print("Installed",len(seen),"unique scenes. Backup:",backup)
