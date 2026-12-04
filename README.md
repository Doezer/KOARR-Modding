# KOARR Modding

Independent utility mods for **Kingdoms of Amalur: Re-Reckoning**.
Install only the mod ZIPs you want; the repository's source archive is not an installer.

## All Quest Markers on World Map

Show world-map objectives for untracked quests alongside your tracked quest.
**Version 1.0.1 — confirmed working on GOG with Fatesworn and Mod Framework v1.4.**

![All Quest Markers](all-quest-markers/docs/images/header.png)

- [Nexus Mods](https://www.nexusmods.com/kingdomsofamalurrereckoning/mods/97)
- [Download ZIP](all-quest-markers/dist/AllQuestMarkers-1.0.1.zip) · [Checksum](all-quest-markers/dist/AllQuestMarkers-1.0.1.zip.sha256)
- [Installation, screenshot and compatibility](all-quest-markers/README.md)

## Quest Hider

Hide ongoing quests from the journal and filter their objective icons on maps.
Press **F6** to hide/restore a quest and **F7** to switch to the hidden list.
**Version 1.0.0 — journal hiding and restoration confirmed in-game.**

![Quest Hider](quest-hider/docs/images/quest-hider-banner.png)

- [Download ZIP](quest-hider/dist/QuestHider-1.0.0.zip) · [Checksum](quest-hider/dist/QuestHider-1.0.0.zip.sha256)
- [Installation, controls and testing limits](quest-hider/README.md)
- [Nexus listing description](quest-hider/docs/quest-hider-nexus-description.txt) · [Metadata](quest-hider/docs/quest-hider-nexus-metadata.json)

## Inventory Plus

Search the inventory by name with **Ctrl+F**, sort with **Ctrl+S** (name, damage, armor,
requirement, value) and switch categories with seven tabs or **Ctrl+1-7**, while keeping
the game's own item list, cards and actions.
**Version 0.7.4 preview — tabs, search, sorting and scrolling confirmed in-game.**
With ItemScaling or Transmog, the Damage sort follows engine values and can differ from the card.

![Inventory Plus](inventory-plus/docs/images/inventory-plus-banner.png)

- [Download ZIP](inventory-plus/dist/InventoryPlus-0.7.4-preview.zip) · [Checksum](inventory-plus/dist/InventoryPlus-0.7.4-preview.zip.sha256)
- [Installation, controls and compatibility](inventory-plus/README.md)
- [Nexus listing description](inventory-plus/docs/inventory-plus-nexus-description.txt) · [Metadata](inventory-plus/docs/inventory-plus-nexus-metadata.json)
- [Specification](inventory-plus/docs/inventory/spec.md) · [Research](inventory-plus/docs/inventory/research.md) · [Development notes](inventory-plus/docs/inventory/spike.md)

## Requirements and installation

The supported setup is Windows, the GOG edition with Fatesworn, and
[Mod Framework v1.4 by DevCortez](https://www.nexusmods.com/kingdomsofamalurrereckoning/mods/9).
Consult each mod's guide for executable restrictions and testing coverage.

Close the game, extract the chosen mod ZIP beside `koa.exe`, merging `mods`,
and restart. The mods install independently; none requires the others.

## Repository layout and development

AI agents can use the repository's [KOARR modding skill](.agents/skills/koarr-modding/SKILL.md)
for verified runtime contracts, build/test commands, diagnostic workflows and
known UI/native pitfalls. Invoke it as `$koarr-modding` in a client that discovers
repository skills. It is agent documentation, not a game mod or runtime dependency.

```text
all-quest-markers/  Mod manifest, guide, docs, tests, packaging tools and ZIPs
quest-hider/        Mod files, native source, docs, tests, tools and ZIPs
inventory-plus/     Mod files, native source, probe, docs, tests, tools and ZIPs
common/            Shared native bridge and development utilities
```

Each mod folder is its own development root. Run its documented commands from
that folder. ZIPs retain their existing game installation paths (`mods/...`);
the repository layout does not add a folder inside the game.

Build native helpers from the repository root:

```sh
python quest-hider/tools/build_quest_hider.py
python inventory-plus/tools/build_inventory_plus.py
```

Run all offline tests (set `QH_LUA` to a Lua 5.1 interpreter):

```sh
python common/tools/test_all.py
```

Package a mod with its `tools/package*.py` script. Published ZIPs and checksums
are retained byte for byte during this reorganization; no release was replaced.
See [shared utilities](common/README.md) for common dependencies.

Original mod code is [MIT licensed](LICENSE). Game files and framework binaries
are not bundled. Mod Framework is by [DevCortez](https://github.com/DevCortez/KoaModFramework).
