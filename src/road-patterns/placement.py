"""Resolve a reviewed road-local proposal against surveyed geometry and a save DEM."""
import math
from PIL import Image

def locate(scene,site,dem):
    # site centreline is an ordered, metre-spaced or irregular polyline in world X/Z.
    points=site["centreline"];segments=[]
    for a,b in zip(points,points[1:]):
        dx,dz=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dz)
        if n:segments.append((a,dx/n,dz/n,n))
    def world(s,d):
        s+=site["startStation"]
        if s<0:raise ValueError("before surveyed road")
        for (x,z),dx,dz,n in segments:
            if s<=n:return x+dx*s-dz*d*site["side"],z+dz*s+dx*d*site["side"]
            s-=n
        raise ValueError("beyond surveyed road")
    def ground(x,z):
        u=(x-site["demOrigin"][0])/site["metresPerPixel"]
        v=(z-site["demOrigin"][1])/site["metresPerPixel"]
        i,j=math.floor(u),math.floor(v)
        if not(0<=i<dem.width-1 and 0<=j<dem.height-1):raise ValueError("outside DEM")
        return sum(dem.getpixel((i+a,j+b))*(1-abs(u-i-a))*(1-abs(v-j-b)) for a in (0,1) for b in (0,1))*site["heightScale"]/65535
    reasons=set();out=[]
    if site["existingLogs"]+len(scene["pieces"])>600:reasons.add("600-log cap")
    if not site["exclusionSurveyComplete"]:reasons.add("incomplete exclusion survey")
    if not site["verifiedFeature"]:reasons.add("unverified site feature or orientation")
    if site["flagAlreadySet"]:reasons.add("batch already seeded")
    for p in scene["pieces"]:
        a,b=world(*p["start"]),world(*p["end"])
        dx,dz=b[0]-a[0],b[1]-a[1]
        def distance(x,z):
            t=max(0,min(1,((x-a[0])*dx+(z-a[1])*dz)/max(dx*dx+dz*dz,1e-12)))
            return math.hypot(x-a[0]-dx*t,z-a[1]-dz*t)-p["radius"]
        for x,z,r in site["exclusionDiscs"]:
            if distance(x,z)<r:reasons.add("rail, POI or yard clearance")
        for x,z in site["dealers"]:
            if distance(x,z)<300:reasons.add("dealer clearance")
        # Sample full footprint against every segment, including the return leg of a bend.
        count=max(1,math.ceil(math.hypot(dx,dz)/.5))
        for i in range(count+1):
            x,z=a[0]+dx*i/count,a[1]+dz*i/count
            for (cx,cz),tx,tz,n in segments:
                t=max(0,min(n,(x-cx)*tx+(z-cz)*tz))
                clear=math.hypot(x-cx-t*tx,z-cz-t*tz)-p["radius"]-.25
                if site["mainHaul"] and clear<3:reasons.add("6 m haul corridor")
                if clear<site["roadHalfWidth"]:
                    if scene["pattern"] not in ("road_spanner","slide_path","culvert_jam","bridge_approach"):reasons.add("travelled surface")
                    if not site["verifiedBypass"]:reasons.add("route continuity")
        y=p["baseLift"]+p["radius"]
        out.append(dict(p,startXYZ=[a[0],ground(*a)+y,a[1]],endXYZ=[b[0],ground(*b)+y+p["rise"],b[1]]))
    return {"flag":site["flag"],"violations":sorted(reasons),"approvedPieces":[] if reasons else out}
