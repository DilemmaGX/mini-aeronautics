# Included mods

> **mini-aeronautics 0.3.2** · Minecraft 1.21.1 · NeoForge 21.1.269

This table lists the **53** mods and **1** resource pack pinned by the current version, grouped by primary purpose. Mod names link to Modrinth project pages, and author names link to Modrinth user profiles (the RCIF author links to GitHub). Full version numbers, download URLs, and hashes are in the `.pw.toml` files under [`mods/`](mods/) and [`resourcepacks/`](resourcepacks/).

**Installation sides:** “Both” enters the client and server packages, “Client only” enters the client package only, and “Server only” enters the server package only. The current set has **24** mods on both sides, **25** client-only, and **4** server-only; the client package contains **49** mods and **1** resource pack, and the server package contains **28** mods. Exported JAR filenames follow a bracketed purpose tag, English name, and version pattern; the tags and names are defined in [`scripts/mod_names.toml`](scripts/mod_names.toml), while the resource pack keeps its upstream ZIP filename.

Licenses declared on Modrinth and redistribution notes are in [Third-party notices](THIRD-PARTY-NOTICES.md). Original project content is licensed under [BSD-3-Clause](LICENSE.md), which does not apply to third-party mods.

## Core gameplay

| Mod | Author | Version | Side | Description |
| --- | --- | --- | --- | --- |
| [Create Aeronautics](https://modrinth.com/mod/create-aeronautics) | [Creators of Aeronautics](https://github.com/Creators-of-Aeronautics) | 1.3.3 | Both | Add-on for Create adding drivable vehicles such as airships, planes, and automobiles; its distribution includes Aeronautics, Offroad, and Simulated |
| [Create](https://modrinth.com/mod/create) | [simibubi](https://modrinth.com/user/simibubi) | 6.0.10 | Both | Core Create mod adding gear-, stress-, and processing-line machinery; bundles Flywheel 1.0.6 and Ponder 1.0.82 |
| [Farmer's Delight](https://modrinth.com/mod/farmers-delight) | [vectorwing](https://modrinth.com/user/vectorwing) | 1.3.4 | Both | Expands farming, ingredients, and cooking with new crops, cookware, and meals |

## Gameplay utilities

| Mod | Author | Version | Side | Description |
| --- | --- | --- | --- | --- |
| [Liteminer](https://modrinth.com/mod/liteminer) | [iamkaf](https://modrinth.com/user/iamkaf) | 4.8.0 | Both | Hold a hotkey to vein-mine connected blocks, fell trees, or mine preset shapes; this pack installs the NeoForge build with Amber and Konfig for its built-in configuration |

## Libraries

| Mod | Author | Version | Side | Description |
| --- | --- | --- | --- | --- |
| [Sable](https://modrinth.com/mod/sable) | [ryanhcode](https://modrinth.com/user/ryanhcode) | 2.0.6 | Both | Library for moving block structures (sub-levels); bundles Veil |
| [Sophisticated Core](https://modrinth.com/mod/sophisticated-core) | [P3pp3rF1y](https://modrinth.com/user/P3pp3rF1y) | 1.5.56 | Both | Shared library for the Sophisticated series; required by Sophisticated Backpacks in this pack, and contains optional Create compatibility logic |
| [Architectury API](https://modrinth.com/mod/architectury-api) | [MaxNeedsSnacks](https://modrinth.com/user/MaxNeedsSnacks), [Juuz](https://modrinth.com/user/Juuz) | 13.0.12 | Client only | Cross-loader API; used here as a client-side REI prerequisite |
| [Cloth Config API](https://modrinth.com/mod/cloth-config) | [shedaniel](https://modrinth.com/user/shedaniel) | 15.0.166 | Client only | Configuration-screen API; required by REI and Advancements Reloaded, and used by Dynamic FPS and other client mods |
| [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge) | [thedarkcolour](https://modrinth.com/user/thedarkcolour) | 5.14.0 | Client only | Kotlin runtime and language library; client prerequisite for Resourcify, Inventory Profiles Next, and libIPN in this pack, pinned automatically by packwiz with Resourcify |
| [libIPN](https://modrinth.com/mod/libipn) | [blackd](https://modrinth.com/user/blackd) | 6.6.3 | Client only | Client library for Inventory Profiles Next; requires Kotlin for Forge loader version `>=5.7`, satisfied by the bundled 5.14.0 |
| [Amber](https://modrinth.com/mod/amber) | [iamkaf](https://modrinth.com/user/iamkaf) | 11.7.1 | Both | Shared runtime and utility library for iamkaf mods; required by Liteminer 4.8.0 and pinned automatically by packwiz |
| [Konfig](https://modrinth.com/mod/konfig) | [iamkaf](https://modrinth.com/user/iamkaf) | 0.10.3 | Both | Shared configuration library for iamkaf mods; required by Liteminer 4.8.0 and pinned automatically by packwiz |
| [Konkrete](https://modrinth.com/mod/konkrete) | [Keksuccino](https://modrinth.com/user/Keksuccino) | 1.9.9 | Client only | Library for Keksuccino's mods; required by Just Zoom 3.1.0 in this pack |

## Storage and backpacks

| Mod | Author | Version | Side | Description |
| --- | --- | --- | --- | --- |
| [Sophisticated Backpacks](https://modrinth.com/mod/sophisticated-backpacks) | [P3pp3rF1y](https://modrinth.com/user/P3pp3rF1y) | 3.26.30 | Both | Adds upgradeable storage backpacks with many functional upgrades, quick item transfer, and backpack placement |

## Trading utilities

| Mod | Author | Version | Side | Description |
| --- | --- | --- | --- | --- |
| [Trade Cycling](https://modrinth.com/mod/trade-cycling) | [henkelmax](https://modrinth.com/user/henkelmax) | 1.0.23 | Both | Regenerates trades for villagers that have not been traded with, using the refresh button in the trading screen or the default C key; must be installed on both client and server |

## Shaders and rendering

| Mod | Author | Version | Side | Description |
| --- | --- | --- | --- | --- |
| [Sodium](https://modrinth.com/mod/sodium) | [jellysquid3](https://modrinth.com/user/jellysquid3), [IMS](https://modrinth.com/user/IMS), [douira](https://modrinth.com/user/douira) | 0.8.13 | Client only | Rendering optimization that improves frame rate and reduces frame-time variance; required prerequisite for Iris |
| [Sodium Extra](https://modrinth.com/mod/sodium-extra) | [FlashyReese](https://modrinth.com/user/FlashyReese) | 0.9.5 | Client only | Additional Sodium features and rendering options; pinned to the build compatible with Sodium 0.8.13 in this pack so the Iris version constraint remains intact |
| [Reese's Sodium Options](https://modrinth.com/mod/reeses-sodium-options) | [FlashyReese](https://modrinth.com/user/FlashyReese) | 2.2.6 | Client only | Reorganizes and improves Sodium's video settings screen; matches Sodium 0.8.13 exactly |
| [Iris Shaders](https://modrinth.com/mod/iris) | [coderbot](https://modrinth.com/user/coderbot), [IMS](https://modrinth.com/user/IMS) | 1.8.14-beta.1 | Client only | Shader pack loader with OptiFine-style shader support |
| [Iris Veil Compat](https://modrinth.com/mod/iris-veil-compat) | [leon-o](https://modrinth.com/user/leon-o) | 0.4.0-alpha | Client only | Iris shader compatibility rendering for Veil-based mods, including Create Aeronautics |
| [Iris & Oculus Flywheel Compat](https://modrinth.com/mod/iris-flw-compat) | [leon-o](https://modrinth.com/user/leon-o) | 2.4.0 | Client only | Preserves Flywheel's instanced rendering optimization while shaders are enabled |

## Client performance

| Mod | Author | Version | Side | Description |
| --- | --- | --- | --- | --- |
| [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast) | [RaphiMC](https://modrinth.com/user/RaphiMC) | 1.6.16 | Client only | Optimizes immediate-mode rendering for HUD, text, inventories, and similar elements |
| [Entity Culling](https://modrinth.com/mod/entityculling) | [tr7zw](https://modrinth.com/user/tr7zw) | 1.12.3 | Client only | Skips rendering for occluded or otherwise invisible entities |
| [Dynamic FPS](https://modrinth.com/mod/dynamic-fps) | [juliand665](https://modrinth.com/user/juliand665) | 3.11.4 | Client only | Lowers the frame rate when the window is unfocused, idle, or on battery power |

## Memory and runtime optimization

| Mod | Author | Version | Side | Description |
| --- | --- | --- | --- | --- |
| [FerriteCore](https://modrinth.com/mod/ferrite-core) | [malte0811](https://modrinth.com/user/malte0811) | 7.0.3 | Both | Reduces memory usage, effective on both client and server |
| [ModernFix](https://modrinth.com/mod/modernfix) | [embeddedt](https://modrinth.com/user/embeddedt) | 5.29.2 | Both | Improves startup, memory use, and runtime performance, and fixes several upstream issues |
| [Saturn](https://modrinth.com/mod/saturn) | [AbdElAziz](https://modrinth.com/user/AbdElAziz) | 0.1.5 | Both | Reduces memory use and garbage-collection pressure |
| [Lithium](https://modrinth.com/mod/lithium) | [jellysquid3](https://modrinth.com/user/jellysquid3), [2No2Name](https://modrinth.com/user/2No2Name) | 0.15.4 | Both | Optimizes game logic including physics, mob AI, block ticks, and fluids; installing it on both sides covers the integrated server in singleplayer as well as dedicated servers |

## Server world generation optimization

| Mod | Author | Version | Side | Description |
| --- | --- | --- | --- | --- |
| [Alternate Current](https://modrinth.com/mod/alternate-current) | [Space Walker](https://modrinth.com/user/Space%20Walker) | 1.9.0 | Server only | Optimizes redstone dust updates and lowers server overhead from high-frequency redstone contraptions |
| [Noisium](https://modrinth.com/mod/noisium) | [Steveplays](https://modrinth.com/user/Steveplays) | 2.3.0 | Server only | Optimizes noise calculations during world generation and reduces the cost of generating new chunks |

## Server management and networking

| Mod | Author | Version | Side | Description |
| --- | --- | --- | --- | --- |
| [Clumps](https://modrinth.com/mod/clumps) | [jaredlll08](https://modrinth.com/user/jaredlll08) | 19.0.0.1 | Server only | Groups experience orbs to reduce entity and experience-pickup processing overhead |
| [Packet Fixer](https://modrinth.com/mod/packet-fixer) | [TonimatasDEV](https://modrinth.com/user/TonimatasDEV) | 3.3.1 | Both | Adjusts packet, NBT, and timeout-related limits to reduce connection and synchronization issues |
| [Krypton Reno](https://modrinth.com/mod/krypton-fnp) | [4x](https://modrinth.com/user/4x) | 0.2.28.1 | Both | NeoForge network stack optimization |
| [LuckPerms](https://modrinth.com/mod/luckperms) | [lucko](https://modrinth.com/user/lucko) | 5.4.150 | Server only | Permission management using nodes and groups; see below for why this 1.21.1-compatible build is pinned |

## Communication and chat

| Mod | Author | Version | Side | Description |
| --- | --- | --- | --- | --- |
| [Simple Voice Chat](https://modrinth.com/mod/simple-voice-chat) | [henkelmax](https://modrinth.com/user/henkelmax), [BreadLoaf](https://modrinth.com/user/BreadLoaf), [Stridey](https://modrinth.com/user/Stridey) | 2.6.22 | Both | Proximity voice chat; the server listens on UDP `24454` by default |
| [No Chat Reports](https://modrinth.com/mod/no-chat-reports) | [Aizistral](https://modrinth.com/user/Aizistral), [robotkoer](https://modrinth.com/user/robotkoer) | 2.9.1 | Both | Removes chat message signatures and provides chat-reporting controls; installed on both sides in this pack |

## UI, information, and cosmetics

| Mod | Author | Version | Side | Description |
| --- | --- | --- | --- | --- |
| [Jade](https://modrinth.com/mod/jade) | [Snownee](https://modrinth.com/user/Snownee) | 15.10.6 | Both | Block and entity information HUD; the server-side copy supplies data such as container inventories, brewing stand fuel, and bee counts |
| [Jade Addons](https://modrinth.com/mod/jade-addons-forge) | [Snownee](https://modrinth.com/user/Snownee) | 6.1.2 | Both | Mod integration add-ons for Jade; this pack uses its Create information and tooltip support |
| [Jade Sable Compat](https://modrinth.com/mod/jade-sable-compat) | [Maks-gaming](https://modrinth.com/user/Maks-gaming) | 1.3.0 | Client only | Fixes Jade's target-block detection and tooltip display on Sable sub-levels and moving structures |
| [REI](https://modrinth.com/mod/rei) | [shedaniel](https://modrinth.com/user/shedaniel) | 16.0.799 | Client only | Recipe and item-use viewer using shortcuts such as R and U |
| [REI Create Integration Fix (RCIF)](https://modrinth.com/mod/rei-create-integration-fix) | [Peperehobbits](https://github.com/Peperehobbits) | 1.2.1 | Both | Restores REI's ability to read Create recipes; installed on both sides per project metadata, while REI itself is client-only |
| [Advancements Reloaded](https://modrinth.com/mod/advancements-reloaded) | [42atomys](https://modrinth.com/user/42atomys) | 0.6.1 | Client only | Improves advancement categories, search, pinning, and progress-tree display; successor to AdvancementInfo and requires Cloth Config API |
| [AppleSkin](https://modrinth.com/mod/appleskin) | [squeek502](https://modrinth.com/user/squeek502) | 3.0.9 | Both | Displays hunger, saturation, and food restoration values; the server-side copy supplies complete saturation and exhaustion data |
| [Detail Armor Bar Reconstructed](https://modrinth.com/mod/detail-armor-bar-reconstructed) | [Coredex](https://modrinth.com/user/Coredex) | 5.0.2 | Client only | Shows durability, enchantment protection, and other details in the armor bar HUD; NeoForge continuation of Detail Armor Bar |
| [Model Gap Fix](https://modrinth.com/mod/modelfix) | [MehVahdJukaar](https://modrinth.com/user/MehVahdJukaar) | 1.10 | Client only | Fixes gaps in block and item models caused by MC-73186 |
| [Dynamic Crosshair](https://modrinth.com/mod/dynamiccrosshair) | [Crendgrim](https://modrinth.com/user/Crendgrim) | 9.11 | Client only | Changes the crosshair based on the current target and hides it when no interactable target is present; the NeoForge JAR includes its runtime libraries and API |
| [Inventory Profiles Next](https://modrinth.com/mod/inventory-profiles-next) | [blackd](https://modrinth.com/user/blackd) | 2.2.5 | Client only | Client-side inventory sorting, auto-refill, and conditional profile switching; requires libIPN 6.6.3 and Kotlin for Forge 5.14.0 |
| [Just Zoom](https://modrinth.com/mod/just-zoom) | [Keksuccino](https://modrinth.com/user/Keksuccino) | 3.1.0 | Client only | Native NeoForge zoom keybind and spyglass improvements; requires Konkrete 1.9.9. Used in place of the Fabric-only Zoomify builds for Minecraft 1.21.1 |
| [Xaero's Minimap](https://modrinth.com/mod/xaeros-minimap) | [thexaero](https://modrinth.com/user/thexaero) | 26.6.0 | Both | Block-style minimap showing nearby entities, waypoints, and cave mode; shares map textures with World Map |
| [Xaero's World Map](https://modrinth.com/mod/xaeros-world-map) | [thexaero](https://modrinth.com/user/thexaero) | 1.47.0 | Both | Full-screen automatically drawn world map with zoom, waypoints, and Xaero's Minimap integration; opens with M by default |
| [3D Skin Layers](https://modrinth.com/mod/3dskinlayers) | [tr7zw](https://modrinth.com/user/tr7zw) | 1.12.0 | Client only | Renders the outer player skin layer as a 3D layer |
| [CustomSkinLoader](https://modrinth.com/mod/customskinloader) | [xfl03](https://modrinth.com/user/xfl03), [ZekerZhayard](https://modrinth.com/user/zekerzhayard) | 15.2-Universal | Client only | Loads skin, cape, and elytra textures from online skin APIs or local files; the Universal bootstrap JAR loads the bundled Common 15.2 at runtime |

## Resource packs and localization

| Project | Type | Author | Version | Side | Description |
| --- | --- | --- | --- | --- | --- |
| [Resourcify](https://modrinth.com/mod/resourcify) | Mod | [DeDiamondPro](https://modrinth.com/user/DeDiamondPro) | 1.8.10 | Client only | Browses, downloads, and applies resource packs in game, including Modrinth resource pack management; requires Kotlin for Forge 5.14.0 |
| [Translations for Sodium](https://modrinth.com/resourcepack/translations-for-sodium) | Resource pack | [robotkoer](https://modrinth.com/user/robotkoer), [FlashyReese](https://modrinth.com/user/FlashyReese) | 9.6.0 | Client only | Simplified Chinese translations for Sodium's interface and settings; installed as `resourcepacks/SodiumTranslations.zip` and not enabled automatically, so select it manually in game |

## Version and compatibility notes

- **Resourcify 1.8.10 and Kotlin for Forge 5.14.0.** Resourcify's Modrinth metadata marks it as client-only and lists Kotlin for Forge as a required prerequisite; packwiz pinned that prerequisite automatically with Resourcify. Both enter only the client package, and the server does not need either.
- **Dynamic Crosshair 9.11, Inventory Profiles Next 2.2.5, and libIPN 6.6.3.** All three are client-only mods. The Dynamic Crosshair NeoForge JAR includes `dynamiccrosshair-api` and `libbamboo`, and its `neoforge.mods.toml` has no required dependencies, so neither Fabric API nor Connector is installed. The Fabric API dependency listed for this NeoForge version on Modrinth is cross-loader metadata and does not apply to a pure NeoForge environment. The project description warns that Dynamic Crosshair may have issues with ImmediatelyFast; this pack includes ImmediatelyFast 1.6.16, so crosshair and HUD rendering need an in-game client check. The in-game configuration screen that depends on YetAnotherConfigLib is not included, and Cloth Config is not a substitute; omitting YACL does not prevent the mod itself from loading.
- **Inventory Profiles Next 2.2.5 prerequisites.** Its JAR metadata requires libIPN `[6.6.3,6.7)` and Kotlin for Forge loader `>=5.7`; this pack pins libIPN 6.6.3 and Kotlin for Forge 5.14.0, both of which satisfy the requirements. Fabric 2.2.6 is not a NeoForge build, so the current pin is NeoForge 2.2.5. Inventory Profiles Next, libIPN, and Kotlin for Forge enter only the client package.
- **Advancements Reloaded 0.6.1.** The NeoForge JAR for this version requires Cloth Config API `[15.0.0,)`, satisfied by the bundled 15.0.166; the project marks it client-only, so it enters only the client package. All current 1.21.1 NeoForge builds of Advancements Reloaded are beta; this pack pins the latest, 0.6.1. Recheck the Cloth Config constraint before upgrading.
- **Just Zoom 3.1.0 and Konkrete 1.9.9 (native NeoForge zoom).** Just Zoom 3.1.0's NeoForge JAR requires Konkrete `[1.9.0,)`, NeoForge `>=21.1.47`, and Minecraft 1.21.1, all satisfied by Konkrete 1.9.9 and NeoForge 21.1.269. Konkrete 1.9.9 is the NeoForge build for Minecraft 1.21/1.21.1 and requires NeoForge `>=21.0.20-beta`. Both projects mark the server as unsupported, so both are configured as client-only in this pack; packwiz initially marked Konkrete as both-side and it was changed to client. Official Zoomify 1.21.1 builds are Fabric-only, so this pack uses a native NeoForge zoom mod and does not add Sinytra Connector, Forgified Fabric API, Fabric Language Kotlin, or YetAnotherConfigLib. Check the zoom keybind and its spyglass behavior in game.
- **Liteminer 4.8.0, Amber 11.7.1, and Konfig 0.10.3.** Liteminer 4.8.0's JAR metadata requires NeoForge `>=21.1.62`, Amber `[11.7.1+1.21.1,12.0.0)`, and Konfig `[0.10.3+1.21.1,)`. The pack uses NeoForge 21.1.269, Amber 11.7.1, and Konfig 0.10.3, all of which satisfy the constraints and were pinned automatically by packwiz. The project page still mentions Architectury API and Forge Config API Port, but the actual 4.8.0 JAR and Modrinth dependencies no longer require either. The Architectury API in this pack exists only as a client-side REI prerequisite. Liteminer is a both-side gameplay mod, so it enters both export packages.
- **LiteminerConfig+ is not included.** All 21 Modrinth versions of `LiteminerConfig+` are Fabric builds, and the latest 1.21.1 version still depends on Fabric API; no NeoForge build exists, so it cannot be added to this NeoForge pack. Liteminer 4.8.0 already includes a Konfig-based client configuration class and settings-screen entry, and Amber and Konfig are installed with it. A Fabric-only add-on configuration mod is not worth introducing Connector and a Fabric API compatibility layer.
- **Trade Cycling 1.0.23.** Both project metadata and the JAR require installation on client and server, so this pack configures it on both sides. It has no required prerequisites; Visible Traders, listed on Modrinth, is an optional integration and is not included. Do not update only one side, or the connection will fail with missing mods or mismatched versions. The default refresh shortcut is C and can be changed in the in-game key bindings.
- **Translations for Sodium 9.6.0 is a resource pack, not a mod.** It depends on Sodium, which is already in the pack, and the project marks it as client-only. packwiz installs it as `resourcepacks/SodiumTranslations.zip` but does not modify `options.txt` or enable it automatically; enable it in **Options → Resource Packs** in game. If disabled, game startup and other mods are unaffected, and Sodium's interface remains in English.
- **Create Aeronautics 1.3.3** bundles Aeronautics, Offroad, and Simulated in its distribution; it requires Create 6.0.10 and Sable 2.0.x.
- **The rendering stack is constrained by several interdependent versions.** Create Aeronautics 1.3.3 requires Sable 2.0.x. Sable 2.0.7 requires Sodium `>=0.8.14-beta.3`, while Iris 1.8.14-beta.1 depends on Sodium 0.8.13, so the current pins are Sable 2.0.6 and Sodium 0.8.13. Iris Veil Compat 0.4.0-alpha lists Sodium 0.8.13, Sable 2.0.6, Iris 1.8.14-beta.1, Flywheel 1.0.6, and Iris & Oculus Flywheel Compat 2.4.0 as its tested combination. The Sodium Extra 0.9.5 and Reese's Sodium Options 2.2.6 JARs both require an exact Sodium `0.8.13+mc1.21.1` match; Sodium Extra 0.9.6 and 0.9.7 require Sodium `>=0.8.14` and `>=0.8.15` respectively, and Reese's Sodium Options 2.2.7 and later 1.21.1 versions also require `>=0.8.14`, so they were not selected. Updating any of these rendering components requires evaluating the whole group and rebuilding.
- **No Create × Farmer's Delight integration is included.** Only Farmer's Delight itself is included; Create: Central Kitchen, Create: Dragons Plus, and other Create × Farmer's Delight integration mods are not included.
- **Sophisticated Backpacks 3.26.30 and Sophisticated Core 1.5.56.** Sophisticated Core is the backpack's only required prerequisite. Both require NeoForge `>=21.1.229` and Minecraft 1.21.1, satisfied by the current NeoForge 21.1.269. Core includes optional Create compatibility mixins that activate only when Create is detected. None of the optional Modrinth dependencies are installed: Curios API, JEI, Sawmill, Chipped, Crafting Tweaks, Item Borders, or TrashSlot. This pack uses REI instead of JEI; Curios slot integration would require adding Curios API separately.
- **REI compatibility scope.** Create recipes are exposed through RCIF. Farmer's Delight 1.3.4 integrates its recipes with EMI and JEI; REI 16.0.799 does not recognize its custom cooking-pot or cutting-board recipes. As of 2026-12-30, no corresponding Farmer's Delight REI plugin was found on Modrinth. Jade's 3/4 recipe-viewing hotkeys require JEI; this pack uses REI's R/U keys to view recipes and uses.
- **Basis for installation sides.** Alternate Current, Noisium, and LuckPerms mark the client as unsupported in their project metadata and enter only the server package. Clumps is an optional both-side mod, but since experience merging only has an effect on the server, it is placed only in the server package. Lithium is effective on both sides; the client copy improves the integrated server in singleplayer. Architectury API and Cloth Config API serve only the client-side REI and client configuration in this pack. Konkrete is installed on the client only because Just Zoom is its only consumer in this pack. RCIF's project metadata requires installation on both sides, so the server package contains RCIF but not REI itself.
- **Xaero's map mods.** The core functionality of Xaero's Minimap 26.6.0 and Xaero's World Map 1.47.0 runs on the client. Server-side installation provides world identification, server profiles, and usage controls backed by permission systems such as LuckPerms, so this pack installs them on both sides. They integrate with each other and have no required prerequisites; the optional Modrinth dependency Open Parties and Claims is not included.
- **Simple Voice Chat 2.6.22.** This is the stable release selected among current 1.21.1 NeoForge versions; 2.6.28 is beta. It must be installed on both client and server, and the server listens on UDP `24454` by default.
- **LuckPerms 5.4.150 as the 1.21.1-compatible choice.** 5.4.140-neoforge has a player-data loading failure on NeoForge 1.21.1 and returns `Invalid player data` when a player joins. In upstream issue `LuckPerms/LuckPerms#4259`, maintainers updated the build's version metadata, and users reported that 5.4.150-neoforge allows normal joining. Modrinth labels that build for Minecraft 1.21.4, so it does not appear in the default 1.21.1 filtered results; this pack pins it explicitly. 5.4.158 and 5.5.x are less compatible with 1.21.1 and should not be substituted directly; regression-test player login, permission checks, and command contexts before upgrading.
- **No Chat Reports 2.9.1.** Installed on both sides; it removes chat message signatures and disables client chat-reporting functionality. Configuration files are under `config/NoChatReports/`.
- **CustomSkinLoader 15.2-Universal (retained from 0.3.0) and 3D Skin Layers.** CustomSkinLoader has been included since 0.2.0, and 0.3.0 retained the same pinned version without adding it twice. Its Universal JAR is a universal bootstrap for Forge, NeoForge, Fabric, and Quilt that loads the embedded `CustomSkinLoader-Common.jar` at runtime; the NeoForge metadata version is 15.2 and requires NeoForge `>=20.5` and Minecraft `>=1.20.5`. The 3D Skin Layers compatibility table marks CustomSkinLoader as partially supported and points to the [SkinLayers3D-CustomSkinLoader-Bridge](https://modrinth.com/mod/skinlayers3d-customskinloader-bridge). That bridge currently provides only Minecraft 1.21.4 and 1.21.5 builds, and its project description says the conflict appeared in 1.21.4; no 1.21.1 build exists, so this pack does not include the bridge. Rendering when both are enabled on 1.21.1 has not been runtime-verified and needs confirmation through the installation checklist.
- **No shader packs are bundled.** The client includes Sodium, Sodium Extra, Reese's Sodium Options, Iris, and two compatibility mods; shader packs must be placed separately in the instance's `shaderpacks/` directory. Sodium Extra's optional Greenlight and Reese's Sodium Options' optional Controlify are not installed; the incompatible Sodium Options API is not in the pack.

Version and dependency information comes from Modrinth project metadata (collected 2026-12-30; Just Zoom and Konkrete added 2027-01-01). `0.3.2` adds native NeoForge Just Zoom 3.1.0 and Konkrete 1.9.9 on the client only. Its metadata and export packages pass local static validation, and the release workflow rebuilds the same set of artifacts and uploads the universal `.mrpack` to Modrinth. It is not separately deployed to Modrinth Hosting. `0.3.0` has been upgraded and started on a Modrinth Hosting NeoForge 1.21.1 dedicated server, where 28 server mods, the LuckPerms 5.4.150 permission handler, Hard difficulty, and offline authentication mode were confirmed. Full client, rendering, voice, and gameplay flows still require verification through the [Startup checklist](docs/installation.md#startup-checklist).

---

The category layout and table format are based on Fabulously Optimized's [Included mods](https://wiki.download.fo/included-mods).
