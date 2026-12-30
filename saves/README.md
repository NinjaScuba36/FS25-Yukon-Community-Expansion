# Saves

## save10_yukon_recovery — "Yukon Recovery" (Save 10)

Fresh-start career on RGC Yukon Valley 16x with every world change from Save 9 kept, plus the lot 47 Yukon Northern Outpost. $100,000, no loan, no land, no vehicles. See [docs/SAVE10_GO_LIVE_HANDOFF.md](../docs/SAVE10_GO_LIVE_HANDOFF.md).

### Install

1. Install every mod in the **Required** list: [manifests/SAVE10_REQUIRED_MODS.md](../manifests/SAVE10_REQUIRED_MODS.md). The original Yukon mods are in [`yukon-mods/`](../yukon-mods/). Copy those zips straight into `Documents/My Games/FarmingSimulator2025/mods` without unzipping them. Get everything else, including the map, from its author.
2. Copy the contents of `save10_yukon_recovery/` into an empty slot folder, for example `Documents/My Games/FarmingSimulator2025/savegame10/`.
3. Start FS25 and load "Yukon Recovery". The first load takes longer while terrain caches rebuild and the island work runs once. Save after the "Back country laid down" message.

### Notes

- `yukonOutpost.xml` is a marker. Townworks 2.5.9 and Windfall 2.7.2 only build the island in a save that has it.
- Some files contain the owner's local profile path; the game ignores those on other PCs. Do not make this repo public with the save in it.
- `FS25_YukonNorthernIndustries`, `FS25_YukonRockCrusher` and `FS25_YukonWetScreen` are local builds that include third-party assets. They are not uploaded. `FS25_YukonNorthernIndustries` is required for this save.
