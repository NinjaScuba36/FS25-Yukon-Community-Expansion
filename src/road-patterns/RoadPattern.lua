-- Single-player construction-menu proof build. Physical logs are saved by FS25.
RoadPattern = {}
function RoadPattern.prerequisitesPresent() return true end
function RoadPattern.registerEventListeners(t)
    SpecializationUtil.registerEventListener(t,"onFinalizePlacement",RoadPattern)
end
function RoadPattern:onFinalizePlacement()
    local name=self.configFileName:match("([^/\\]+)%.xml$")
    local scene=RoadPatternData[name]
    if not scene then return end
    -- Embedded map layouts retain their scenery until the live split-log budget is verified.
    local embedded=self.savegame and self.savegame.xmlFile:getString(self.savegame.key.."#uniqueId") or self.uniqueId or ""
    local physical=scene.harvestable and not string.match(embedded,"^yhiRoad")
    local parent
    I3DUtil.iterateRecursively(self.rootNode,function(n)
        if getName(n)=="pieces" then parent=n end
    end)
    if parent==nil or getNumOfChildren(parent)~=#scene.pieces then
        Logging.error("Road pattern hierarchy mismatch: %s",name)
        return
    end
    for i,p in ipairs(scene.pieces) do
        local node=getChildAt(parent,i-1)
        local x,_,z=getWorldTranslation(node)
        local ex,_,ez=localToWorld(self.rootNode,p.ex,0,p.ez)
        local terrain=g_currentMission.terrainRootNode
        local y=getTerrainHeightAtWorldPos(terrain,x,0,z)
        local ey=getTerrainHeightAtWorldPos(terrain,ex,0,ez)
        setWorldTranslation(node,x,y+p.lift+p.r,z)
        local dx,dy,dz=ex-x,ey-y+p.rise,ez-z
        local length=math.sqrt(dx*dx+dy*dy+dz*dz)
        if length>.001 then
            dx,dy,dz=dx/length,dy/length,dz/length
            if math.abs(dy)<.999 then setDirection(node,dx,dy,dz,0,1,0) end
        end
        if physical then
            local desc=g_treePlantManager:getTreeTypeDescFromName(p.species)
            if desc then
                if self.isServer and not self.isLoadedFromSavegame then
                    g_treePlantManager:loadTreeTrunk(desc,x,y+p.lift,z,dx,dy,dz,p.length,#desc.stages,1,true,false)
                end
                setVisibility(node,false)
            end
        end
    end
end


