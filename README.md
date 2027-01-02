# NinjaScuba — Yukon Valley Community Expansion

> [!WARNING]
> **Single player only. Not tested on multiplayer or dedicated servers.**
> These saves and mods have only ever been run solo. Most of the Yukon mods are marked single-player only, so the game won't offer them in multiplayer. Some of the others are marked multiplayer-capable, but that has never been tested either.
> Solo testing is also partial: not every map, mod or feature has been checked in game. Back up your saves first.

An independently developed, free community expansion for Farming Simulator 25 and RGC's Yukon Valley 16x. The goal is a believable northern industrial town, with accessible deliveries, coherent production chains, and a small installation footprint.

**Status: public development repository.** **Download the playable save: [Yukon Recovery — public v2](https://github.com/NinjaScuba36/FS25-Yukon-Community-Expansion/releases/latest)** (needs the mods in [its required list](manifests/PUBLIC_V2_REQUIRED_MODS.md); no paid DLC). **New: [Saves 11–15](saves/README.md#saves-1115--one-fresh-career-per-map-2026-12-30)** — fresh careers on Yukon 16x, Back Country TF, Riverbend Timbers, Yukon Back Country V2 and Mountain Gold, each with its own minimal mod list. No affiliation with or endorsement by RGC or GIANTS Software is implied. Mod for Farming Simulator.

## Design direction

- Distinct commercial, agricultural, forestry, industrial, energy and freight districts.
- Preserve existing base-map businesses, field boundaries, transport corridors and the animal dealer yard.
- Repave established streets, clear genuine collision conflicts, and restore purposeful vegetation and decor after validating access.
- Side receiving yards for storefronts, rear receiving for military logistics, and large, accessible industrial delivery areas.
- NPC/public commerce; current economy prices retained, missing prices addressed only after validation.
- Optional interoperability with equipment and realism mods instead of requiring a personal mod collection.

## Installation (planned, not yet available)

1. Obtain the original [RGC Yukon Valley 16x map](https://realisticgamingcrew.itch.io/yukon-valley-16x) from its creator.
2. Install the eventual community expansion ZIP and only its documented mandatory dependencies.
3. Start a new career using the supported map version and enable the expansion and its required dependencies.

No purchase, donation, or subscription will be required. The goal is fewer than ten required ZIPs including the map, ideally fewer. The dependency count remains unverified.

## Solo pack for Saves 11–15

Pick a map in [saves/README.md](saves/README.md), get the mods in its list, and copy in our own mods from [`yukon-mods/`](yukon-mods/README.md). The maps and everyone else's mods are not included; download them from their authors.

## Development

- `main`: stable release baseline; no playable release yet.
- `develop`: integration work.
- `experimental`: isolated experiments.
- `release-candidate`: tested candidate builds.

Read [development workflow](docs/DEVELOPMENT.md), [release checklist](docs/RELEASE_CHECKLIST.md), [design brief](design/TOWN_PLAN.md), and [dependency manifest](manifests/dependencies.json) before contributing.

Logs, third-party mods, unpublished asset files and credentials must not be committed. Player saves stay out too, with one exception the owner asked for: Save 10 "Yukon Recovery" and the original Yukon mods on branch `save10-yukon-recovery` (see [saves/README.md](saves/README.md) and [the required mod list](manifests/SAVE10_REQUIRED_MODS.md)). Do not repackage an existing mod or map without authorization. See [credits](CREDITS.md) and [rights policy](LICENSE.md).
