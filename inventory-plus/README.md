# Inventory Plus — search, sorting and category buttons, 1.0.0

![Inventory Plus](docs/images/inventory-plus-banner.png)

Find an item by name in your current inventory category, then use the game's
normal item details and actions. Sort names within the native subcategories
without changing their order or merging their item contexts.

**Navigation:** Inventory keeps its native item list, details,
equipment comparisons and actions, while the original category menu is replaced
by seven buttons: **Primary, Secondary, Armor, Accessories, Consumables, Items,
Junk**. Primary and Secondary are the game's separate weapon-slot contexts, not
a combined weapon filter. Their native eligibility checks and Equip behavior
remain in use. No items are equipped merely by browsing either slot.

Click the buttons or use **Ctrl+1-7**. Opening Inventory enters the last viewed
category (Primary initially). Back clears an active search first, then leaves
Inventory instead of reopening the old category hierarchy. Other ledger sections
keep their native navigation. The seven tabs (short names: Pri, Sec, Arm, Acc, Con, Itm, Jnk) sit in four columns and two rows, with a third row holding
clickable **Sort: <order>** and **Find: <query>** buttons (the same actions as Ctrl+S and Ctrl+F;
the sort button shows the active order). The item details and character pane stay native. Captions are English.

**Sorting:** Ctrl+S (or the Sort button) cycles native order, Name A-Z, Name Z-A and, where they
apply, **Damage** (Primary/Secondary), **Armor** (Armor), **Req** (the largest attribute or level
requirement; weapons, armor, accessories) and **Value** (item cost; every category), all high to
low. Unreadable values sort last, never as zero; ties fall back to name, then native order. The
sort applies within each native subcategory header and never changes items. A stat sort resets to
Name A-Z when you switch to a category it does not apply to. Version history and the reasoning
behind each fix are in the [development notes](docs/inventory/spike.md).

**Confirmed against item cards:** Damage is the number at the top of a weapon card: its direct
damage lines plus any damage over time (Oak Staff 35 Lightning + 23 Shocking = 58; Emboldening
Chakrams 25 + 16 + 31 Burning = 72; Infected Longsword 31 + 12 + 19 Poison = 62; Trencher
74 + 27 = 101; Daggers 13 + 13 = 26; Charged Faeblades 26 + 15 + 6 Lightning + 3 Shocking = 50). Ctrl+D
lists each damage type's direct and over-time amount next to the total. Armor is the armor rating
the card shows (a hood read 27 raw and 51 scaled, and the card said 51). Value orders
by the game's item cost, which sets the merchant sell price; the inventory does not
display it, so it is a sell-price order rather than a number you can check. **Ctrl+D**
logs the underlying numbers for the selected item to the framework log. An All view remains planned.

**With ItemScaling or Transmog, Damage can differ from the card.** The sort uses the engine's
damage values, which those mods change, while the card keeps some of the item's original rows.
Tested on 4 December 2026 (0.7.4): Longbow of Starvation card 39, sort 49 and Sceptre of Voracity
card 39, sort 47 (ItemScaling); a transmogrified crafted Chakrams card 93, sort 159 (Burning 40 on
the card, 102 in the engine). Unmodified weapons matched exactly (Chakrams of Craft 48, Staff of
Craft 44, Savage Sceptre 37). This is intended: no single rule reproduces the card under those
mods, and the engine value keeps the order consistent. Armor (81, 162) and Req (levels 6, 6, 4, 7)
matched the cards in the same test.

[Download 1.0.0](https://raw.githubusercontent.com/Doezer/KOARR-Modding/main/inventory-plus/dist/InventoryPlus-1.0.0.zip)
· [SHA-256](https://raw.githubusercontent.com/Doezer/KOARR-Modding/main/inventory-plus/dist/InventoryPlus-1.0.0.zip.sha256)

## Dependencies

Only the Mod Framework (and the native helper shipped in this ZIP). The sorts read the game's own
`ACTOR` and `character_data` functions, the same ones the item cards use, so no other mod is
required: ItemScaling, Transmog and the rest are optional. When one changes item stats, the
Damage sort follows the engine's values, which can differ from the card (see above). A test fails if the adapter ever reads a global
outside the game's own modules.

## Installation

Requires GOG Re-Reckoning with Fatesworn and Mod Framework v1.4, matching the build
used for Quest Hider and the inventory exports. The native helper checks PE
identity, Lua API fingerprints and the framework registration hook. Steam and Epic
are untested: an identical executable works, a different one leaves the inventory vanilla. Quest Hider and All Quest Markers are optional and unchanged.

Close the game and extract the complete ZIP beside `koa.exe`, merging `mods`.
When upgrading, replace the complete ZIP, including the DLL, JSON and the new
`mods/InventoryPlus/navigation.lua`. The adapter requires the 0.6.0 native bridge DLL included in this ZIP. Restart the game completely. Remove `mods/inventory_plus_probe.json` after
the diagnostic run; the working mod does not require it.

```text
mods/
├── inventory_plus.json
├── inventory_plus_native.dll
└── InventoryPlus/
    ├── model.lua
    ├── navigation.lua
    └── inventory_plus.lua
```

No console command is needed. The model is loaded by the framework before its
adapter; no nested asset loader is used during startup.

## Controls

- **Click tabs / Ctrl+1-7:** switch categories while browsing an item list. Ctrl+digits can be
  chained without releasing the keys; the newest press wins.
- **Ctrl+F:** open the native search dialog. Confirm to apply a name filter.
- **Ctrl+S / Sort button:** cycle native order → Name A–Z → Name Z–A → Damage (Primary/Secondary) → Armor (Armor) → Req (gear) → Value → native order. Options that do not apply to the category are skipped.
- **Ctrl+F / Find button:** same as Ctrl+F above.
- **Ctrl+D:** diagnostic; logs the selected item's native damage/armor tables, requirements and value.
- **Escape / native Back action:** clear an active search first. A further press
  follows the normal Back behavior. This retains your chosen sort.
- Cancel in the search dialog keeps your previous query.

The shorter footer shows the controls when idle, or a short query/count and
**Esc: Clear** during search. Counts mean matching items / items in the current
native category, not used bag capacity. Names in the hint are shortened; Ctrl+F
shows the full query for editing. Sorting applies within each native header.

Search expands the category groups when it starts, so items in previously
collapsed subcategories can match. You can collapse/expand groups while searching;
header counts still describe all matches. Clearing search restores the expansion
state from before the search. Search text resets when the native inventory page
opens; sort stays selected during the running session.

The native dialog retains its initial text if confirmed completely empty. Use
Escape after leaving the dialog to clear search. Keyboard shortcuts are required
for the new controls in this release; ordinary mouse/controller browsing remains
native. Full controller-only search is not claimed. The new category buttons require mouse
or Ctrl+1–7; controller-only category switching is not yet implemented.

## Matching and item behavior

Search uses literal substrings of the item's displayed inventory name, including
custom names. The helper reads the same stored name as the native label formatter. Windows invariant
Unicode lowercase handles case; accents remain significant. This does not
promise every language's full case-folding equivalences or locale-specific sort
order. Name sorting compares the lowercase UTF-8 names, retaining native order
for duplicate names.

Filtering/sorting projects a fresh native row snapshot. Each item row retains its
original handle and stack/context fields. Selection follows that handle when it
remains visible, or moves to the nearest remaining item. Selection is restored
before the original item-card refresh, including tooltip observers. Native
category headers and their index map are rebuilt together.

No matches leaves category headers with zero counts and no selected item details
or item actions. Missing name/normalization data disables the view change and
shows the native list rather than silently omitting unrecognized items. Removed
handles are checked before a selected item is returned while a view is active.

**Destroy all junk is blocked while search is active**, because that native
operation includes items hidden by the query. Clear search to use it. Single-item
Equip/Use/Junk and their native confirmation paths retain the game's behavior.
The mod does not add automated item actions, capacity changes or save edits.

## What has been validated

**0.7.4 (4 December 2026), released unchanged as 1.0.0: every step of the [test session](docs/inventory/test-session.md)
passed** on the supported GOG build with ItemScaling, Transmog, HoverCards and InventoryLimits
installed: the seven tabs (clicks and Ctrl+1-7), the Sort/Find buttons, search and clearing,
Back and ledger navigation, wheel scrolling, and the Damage, Armor, Req and Value sorts. Armor
and Req matched the item cards; Damage matched unmodified weapons and differs on ItemScaling or
Transmog items as described above.

Offline checks cover native-handle routing after filtering/sorting, duplicate names, stacks,
collapsed groups and header counts, empty results, removed items, metadata failures,
Unicode-aware model behavior, modal guards, bounded input waits and the stat readers (emulated
at several image bases). This release is not a claim that every item action, locale,
resolution or other UI mod has been tested in-game. Report problems with the full framework
log; the `[InventoryPlus]` and `Stats:` lines (Ctrl+D) are the useful ones.

Earlier previews (0.2.1 to 0.7.4) were removed from `dist/` after 1.0.0 and remain available from the
repository history, for example the
[0.7.4 preview](https://raw.githubusercontent.com/Doezer/KOARR-Modding/d4c9d49/inventory-plus/dist/InventoryPlus-0.7.4-preview.zip).

## Removal and development

Run the development commands from the repository’s `inventory-plus/` folder.

Close the game. Remove both `mods/inventory_plus.json` and
`mods/inventory_plus_native.dll`, plus `mods/InventoryPlus/`, then restart.
The framework loads DLLs even without their JSON. No preferences are stored.

```sh
python tools/build_inventory_plus.py
QH_LUA=/path/to/lua5.1 python -m unittest discover -s tests -q
python tools/package_inventory_plus.py
```

See the [source audit and gate status](https://github.com/Doezer/KOARR-Modding/blob/main/inventory-plus/docs/inventory/spike.md)
and [target specification](https://github.com/Doezer/KOARR-Modding/blob/main/inventory-plus/docs/inventory/spec.md).
No game code or assets are distributed.
