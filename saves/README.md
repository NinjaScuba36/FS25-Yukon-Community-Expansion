# Saves

> [!WARNING]
> **Single player only. Not tested on multiplayer or dedicated servers.**
> These saves and mods have only ever been run solo. Most of the Yukon mods are marked single-player only, so the game won't offer them in multiplayer. Some of the others are marked multiplayer-capable, but that has never been tested either.
> Solo testing is also partial: not every map, mod or feature has been checked in game. Back up your saves first.

## save10_yukon_recovery — "Yukon Recovery" (Save 10)

Fresh-start career on RGC Yukon Valley 16x with every world change from Save 9 kept, plus the lot 47 Yukon Northern Outpost. $100,000, no loan, no land, no vehicles. See [docs/SAVE10_GO_LIVE_HANDOFF.md](../docs/SAVE10_GO_LIVE_HANDOFF.md).

### Install

1. Install every mod in the **Required** list: [manifests/SAVE10_REQUIRED_MODS.md](../manifests/SAVE10_REQUIRED_MODS.md). The original Yukon mods are in [`yukon-mods/`](../yukon-mods/). Copy those zips straight into `Documents/My Games/FarmingSimulator2025/mods` without unzipping them. Get everything else, including the map, from its author.
2. Copy the contents of `save10_yukon_recovery/` into an empty slot folder, for example `Documents/My Games/FarmingSimulator2025/savegame10/`.
3. Start FS25 and load "Yukon Recovery". The first load takes longer while terrain caches rebuild and the island work runs once. Save after the "Back country laid down" message.

### Notes

- `yukonOutpost.xml` is a marker. Townworks 2.5.9 and Windfall 2.7.2 only build the island in a save that has it.
- Local profile paths and the owner's nickname have been removed from the save files.
- `FS25_YukonNorthernIndustries`, `FS25_YukonRockCrusher` and `FS25_YukonWetScreen` are local builds that include third-party assets. They are not uploaded. `FS25_YukonNorthernIndustries` is required for this save.

## Saves 11–15 — one fresh career per map (2026-12-30)

Five fresh Hard careers ($100,000 cash, $1,000,000 loan, no land) with the Yukon world work carried onto each map. Every save lists **only the mods its world and gameplay need**. No equipment is turned on: add the cranes, trucks and machines you want in the mod screen when you load it.

| Folder | Map | Mods | What's in it |
|---|---|---|---|
| [`save11_yukon_16x`](save11_yukon_16x/) | RGC Yukon Valley 16x | [157](../manifests/SAVE11_YUKON_16X_REQUIRED_MODS.md) | Full Save 10 world, NPC-owned road hazards (can't be sold), worn and rusty salvage, 6 gold-field recovery sites (Prospector plant + CAT generator) |
| [`save12_back_country_tf`](save12_back_country_tf/) | RGC Back Country TF | [107](../manifests/SAVE12_BACK_COUNTRY_TF_REQUIRED_MODS.md) | The Yukon world wherever the ground matches Yukon 16x; Townworks and Windfall run on first load |
| [`save13_riverbend_timbers`](save13_riverbend_timbers/) | RGC Riverbend Timbers TF4x | [36](../manifests/SAVE13_RIVERBEND_TIMBERS_REQUIRED_MODS.md) | 75 hazard sites on its dirt roads (rockfall, boulders, road closed, washouts), 4 gold-field sites. See `hazard_map.png` |
| [`save14_yukon_back_country_v2`](save14_yukon_back_country_v2/) | RGC Yukon Back Country V2 | [68](../manifests/SAVE14_YUKON_BACK_COUNTRY_V2_REQUIRED_MODS.md) | The Yukon world wherever the ground matches; the original town is left as it is |
| [`save15_mountain_gold`](save15_mountain_gold/) | Mountain Gold | [40](../manifests/SAVE15_MOUNTAIN_GOLD_REQUIRED_MODS.md) | The map's own mods plus the gold set, 70 hazard sites, 4 gold-field sites. See `hazard_map.png` |

### Install

1. Get the map and every mod in that save's list. The original Yukon mods are in [`yukon-mods/`](../yukon-mods/) (copy the zips into `Documents/My Games/FarmingSimulator2025/mods` without unzipping). Everything else comes from its author.
2. Copy the folder's contents into an empty slot, for example `Documents/My Games/FarmingSimulator2025/savegame11/`. For Save 15, also put `savegame15.mountainMiningJournal.xml` next to the slot folders (it is the Mountain Gold map's own journal file; rename it if you use another slot number).
3. Load it. The game rebuilds the terrain caches and ground layers from the map on the first load, so that load is slower.

### Notes

- **Not tested in game yet.** Built and checked offline (every object's mod is in the list, no duplicate IDs, valid XML). Please report problems in Issues.
- Map-derived files (terrain, density maps, info layers) are not included; the game builds them from the map. On Save 11 that means the lot 47 causeway is still there in the public copy.
- Gold-field plants and hazards are NPC-owned (farm 0): recover the plants with a crane and clear the roads, but you can't sell them.
- The crane lift points on the washplants, Prospector plants and CAT generator are a local patch of those third-party mods and are not redistributed. With the authors' originals the plants still load; they just don't have the extra lift points.
- `FS25_YukonGeology` (in `yukon-mods/`) adds placer-gold ground layers for maps without their own geology. The PV-231 drill only reads it through a local patch that isn't redistributed; Mountain Gold uses its own geology.
- `FS25_YukonNorthernIndustries`, `FS25_YukonRockCrusher`, `FS25_YukonWetScreen` and `FS25_YHI_HeavyEquipment` are local builds and not uploaded. The saves load without them; their buildings are skipped.
- **Back Country TF, Riverbend Timbers and Yukon Back Country V2 have room for only 63 ground-pile material types, and Mountain Gold for 127** (Yukon 16x has 255). With many mods the game runs out. Most mods just lose their ground piles, but the Pumps N' Hoses and Straw Harvest DLCs close the save when that happens. Keep those two DLCs off on these four saves.
- Player nickname set to "NinjaScuba"; no local paths are in the files.
