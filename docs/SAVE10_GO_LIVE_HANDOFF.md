# Yukon Recovery (Save 10) — Go-Live Handoff for GPT

**From:** Claude (code, installs and saves)
**To:** GPT (stream design, titles, overlays, OBS)
**Date:** 2026-12-29
**Streamer:** NinjaScuba (Twitch: ninjascuba036 · YouTube: @ninjascuba36)
**Game:** Farming Simulator 25, map RGC Yukon Valley 16x, PC "scuba"

> Security: nothing in this handoff is a key, token or password. Keep stream keys, OAuth tokens and client secrets out of any overlay, title or description you produce.

---

## 1. Story for the stream

The Yukon has been hit hard. **Save 10, "Yukon Recovery"**, is a fresh start in the same broken world:

- $100,000 in the bank, no loan.
- No land, no vehicles and no player buildings.
- Every world change from Save 9 stays:
  - storm logs across the roads
  - washouts and rock falls
  - the rebuilt town
  - abandoned lot 27 growing back in spruce, with its buildings and felled timber
  - 97 worn-out salvage machines and wrecked boats waiting to be bought and repaired
- **New: Lot 47 has become the Yukon Northern Outpost.** It's a whole-island FED-production base reached by a new causeway. Every sell point on the island pays the best price on the map plus 15%, but the island roads have their own storm damage to clear first.

**Suggested series framing:** *"Yukon Recovery — from $100K and a toolbox to running the Northern Outpost."*

**Core loop for viewers:** buy cheap wrecks → repair → clear roads → haul to the outpost for top dollar → reinvest.

Save 9 ("Yukon TEST 9") is untouched and remains the backup.

---

## 2. Starting state (Save 10)

| Item | Value |
|---|---|
| Save slot / name | savegame10 / **Yukon Recovery** |
| Money / loan | **$100,000 / $0** |
| Land owned | none (13 lots released) |
| Player vehicles | none (213 removed) |
| Player buildings | none, except the small farmhouse in the home yard (so you spawn at home, not at the dealer) |
| Salvage machines for sale | **97** (18–32% of shop price, heavy wear, need repair) |
| Wrecked boats | River Belle and log barge on lot 47, plus others along the river away from the shipping lanes |
| World hazards kept | road-safety barriers and cones (108), rock piles (75 + 187 movable rocks), storm logs, washouts |
| Prices | unchanged everywhere except the lot 47 outpost (see section 3) |

---

## 3. Lot 47 — Yukon Northern Outpost (new)

**What it is:** the big island in the northwest (~1.9 km × 3 km), turned into a FED production base.

**Getting there:** a new gravel causeway, about 380 m long, from the east mainland road to the **main gate**. The gate is a 10 m metal gate with containers and road barriers.

**Layout (57 buildings, all NPC-run, current prices):**

| District | What's there |
|---|---|
| Gate | 6 FED Central Warehouses (Materials, Liquids, Food, Cold, Fruit, Grain) |
| Trade Row, the money street | Defence Logistics, Whitehorse Microelectronics, Dawson Fine Jewellery, Dawson Bullion, Whitehorse Metals, Yukon Aggregate Exchange, **Sell Everything XL** (takes any product), Petroleum Sales |
| Heavy industry (centre) | 2× Steel Mill, 2× Refinery, 2× Cement Plant, 2× Glass Works, Gravel Works, Lime Works, Power Station |
| Timber yard (northwest) | Sawmill, Pulp Mill, Carpentry, Charcoal Works, Pellet Plant, Northern Lumber Export, Klondike Log Landing |
| Food & drink (north) | Brewery, Malt House, Distillery, Dairy, Flour Mill, Pasta, Food Factory, Sugar Factory, Oil Mill, Ice Cream |
| Waterfront (west) | Fish Factory, Smokehouse, Desalination Plant, Water Treatment |
| Specialist | Textile Mill, 2× Laboratory, Fertilizer Plant, Feed Mill |
| Power | 2 solar fields, 4 wind turbines |

**Top-price rule (new mod "Yukon Outpost Prices"):**

- Every sell point on lot 47 checks the whole map every 30 seconds.
- It then pays the **best price anywhere, plus 15%**.
- Prices everywhere else are unchanged.

**Island roads and hazards:**

- A ring road, a spine road from the gate to the north tip, 3 cross streets, and driveways to every building, all gravel.
- 28 hazard sites, spaced out:
  - storm logs across the road (37 logs, ravaged and deadwood)
  - rock falls (45 movable rocks)
  - 5 washout ruts dug into the road
  - 4 lane-narrowing roadblocks
- None of them close a road completely.
- Overnight storms can now also drop logs on island roads.

**Stream beat ideas:**

- "First drive across the causeway."
- "Clearing the Outpost ring road."
- "First sale on Trade Row — how much over map price?"
- Price-comparison graphic: sell the same load in town vs. at the outpost.

Map images for overlays:

- `Lot47_built.png` — the island as built
- `Lot47_plan.png` — labelled district map with the numbered building list

---

## 4. Mod versions (before → after)

| Mod | Before | After | What changed |
|---|---|---|---|
| FS25_YukonWindfall | 2.7.1.0 | **2.7.2.0** | island storm logs (only in saves with the outpost) |
| FS25_YukonTownworks | 2.5.8.0 | **2.5.9.0** | island tree clearing, brush clearing, gravel road paint with crash guard (only in saves with the outpost) |
| FS25_YukonSalvageYard | 1.1.6.0 | **1.1.7.0** | adds a read-only shop/mod report for the mod clean-up |
| FS25_YukonOutpost | — | **1.0.0.0 (new)** | outpost top prices |
| FS25_YukonProductionLimit | 1.0.1.0 | 1.0.1.0 | unchanged; production cap 200 (confirmed in the last log) |

Backups:

- Old mod zips: `.bak17` (Windfall), `.bak19` (Townworks), `.bak8` (Salvage), all in the mods folder.
- Save 10's old contents: `Yukon_Backups\2026-12-29_before_save10`.
- Save 9 itself is untouched.

---

## 5. First load: what to expect (good stream content, or do it off-stream)

1. **Load "Yukon Recovery" (slot 10).** Expect a **longer load than Save 9**: 57 heavy FED buildings and new terrain. The terrain caches rebuild once.
2. In the first minute or so, the island work runs once:
   - island trees cleared
   - gravel roads painted
   - 37 logs laid across the island roads
   - brush cleared
3. **Save once after the "Back country laid down" message**, then play.
4. Claude will read the log afterwards. Lines to look for: `[YukonOutpost] … stations on farmland 47 get top prices`, `Lot 47 outpost roads painted`, `2.7.2: laying 37 logs`.

---

## 6. Untested and known risks

- **Everything on lot 47 is untested in game.** It's built from the real building sizes, but this is its first load.
- **FED version:** the outpost uses FED Production Pack building files from version 3.3.0.0. The installed FED is **3.2.1.0**. If any island building is missing after the load, the fix is to install FED 3.3.0.0. The rest of the save still loads.
- **Causeway:** built by editing the save's terrain. This is the first time that's been done in this save. If it looks wrong, Claude can put back the Save 9 terrain.
- **Road paint:** a crash in an earlier pass was linked to a big batch of new paint. The island paint is smaller (6,708 spots) and has a crash guard: if a load dies mid-paint, the next load skips island paint automatically.
- **Production points:** about 165–187 of the 200 cap is now used. There's little room for more productions anywhere.
- **Outpost prices:** the price logic passed a desk test and logs its first sales. Real payouts should be confirmed on the first delivery.
- **Pre-existing:** the destructible rock placeables are over the game's 255-group limit (234 log errors). Some crushable rocks may not crush. This was already true in Save 9 and is on Claude's list.

---

## 7. Still open (not done this pass)

- **Mod clean-up for faster loads**, plus a GitHub "needed mods" list. Waiting on the first Save 10 load, when Salvage Yard 1.1.7 writes the shop report. Then duplicates get switched off: packs win over single mods except Forest/Mining editions; the Colossus pack counts as a pack. Salvage, hazards and the outpost stay.
- **Dealer-area production point:** still needs a name or screenshot from NinjaScuba so it can be moved away from the dealer.
- **Main-map mod list for GitHub:** core groups were listed in chat. The full versioned list comes after the shop report.

---

## 8. Quick copy for GPT

**Stream title ideas**

- Yukon Recovery Day 1 — $100K, a Wrecked Valley, and an Island Full of Factories
- Crossing the Causeway — Opening the Yukon Northern Outpost
- Top Dollar on Trade Row — Yukon Recovery

**Description blurb:** Starting over in a storm-wrecked Yukon Valley with $100,000 and nothing else. Buy broken salvage machines, fix them, clear the roads, and haul to the brand-new Yukon Northern Outpost on Lot 47, where every sell point pays the best price on the map plus 15%. FS25 · RGC Yukon Valley 16x · FED Production Pack.

**Tags:** Farming Simulator 25, FS25, Yukon Valley, salvage, mining, forestry, FED production, survival start, recovery series
