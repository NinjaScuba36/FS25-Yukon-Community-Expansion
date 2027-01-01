# Yukon road patterns (Codex), 0.1.0.0

**Not tested in the game.** Only static file checks have been run.

Fallen-log and tree-litter scenes for road shoulders: 60 variants (15 patterns, 4 each) in
`yukon-mods/FS25_YukonRoadPatternsQA.zip`. Single player only. Uses base-game tree models by reference.

SHA-256: `7d97488ddeb44498b69dff0994d2dbc57b603069d3c82aa52e13e5fea93a9034`

## Layouts on the owner's saves

| Save | Map | Scenes |
|---|---|---|
| 11 | `RGC_Yukon_Valley` | 14 |
| 12 | `RGC_Back_Country_TF` | 17 |
| 13 | `RGC_Riverbend_Timbers_TF4x` | 13 |
| 15 | `FS25_MountainGoldMine` | 16 |

World coordinates are in `placements.json`. Save files are not included, so installing the mod alone
does not place these layouts; buy scenes from the construction menu (Decoration).

## Known limits

- Decks and windrows in the saved layouts are scenery only. Ones bought from the menu are meant to
  spawn real logs (untested), and that timber stays after the marker is sold.
- Road clearance, dealer and rail distances and the log count have not been checked in game.

## Scripts

Kept for reference. They are not a standalone build: `build.py` needs the oilfield model helper
(`codex-drilling/model.py`), GIANTS `i3dConverter.exe` and a local game install, none of which are here.
`install_maps.py` writes into save folders; back up before using it.
