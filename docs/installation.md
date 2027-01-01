# Installation and startup checklist

**Requirements:** Minecraft 1.21.1, NeoForge 21.1.269, Java 21.

The commands below use the current repository path `DilemmaGX/mini-aeronautics`; replace it with your own path after forking. `pack.toml` must be publicly accessible through `raw.githubusercontent.com` for packwiz-installer to synchronize automatically.

## Client

### Option 1: packwiz-installer automatic sync

For Prism Launcher or MultiMC. Before each launch, the installer reads [pack.toml](../pack.toml) from the `main` branch, installs the `client` and `both` mods (49 total) and the 1 client resource pack under `resourcepacks/`, and skips server-only mods.

1. Create a Minecraft `1.21.1` instance with NeoForge `21.1.269`.
2. Download [packwiz-installer-bootstrap v0.0.3](https://github.com/packwiz/packwiz-installer-bootstrap/releases/download/v0.0.3/packwiz-installer-bootstrap.jar) and place the bootstrapper in the instance's game directory (next to `options.txt`; called `minecraft` or `.minecraft` depending on the launcher).
3. In the launcher, open **Settings → Custom commands**, enable **Custom Commands**, and enter this in **Pre-launch command**:

   ```text
   "$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/DilemmaGX/mini-aeronautics/main/pack.toml
   ```

4. Start the instance. The installed files track the current metadata on the `main` branch.

### Option 2: Importing `.mrpack`

Download `mini-aeronautics-<version>-client.mrpack` from the GitHub Release and import it with Modrinth App or Prism Launcher. Alternatively, use the universal `.mrpack` version on the Modrinth project page (currently Unlisted and accessible only by direct link). Both are fixed version snapshots; to update, download a new Release or install a new version from the Modrinth project page.

### Option 3: Using `client.zip`

`client.zip` is a CurseForge-format archive with embedded mod files. First create a Minecraft `1.21.1` + NeoForge `21.1.269` client instance, then merge the contents of `overrides/` into the instance's game directory. The archive does not contain a launcher, NeoForge installer, configuration, or world data.

### Enabling the resource pack and localization

The client includes the Translations for Sodium resource pack at `resourcepacks/SodiumTranslations.zip`. Neither packwiz nor the modpack export enables it for you; turn it on in **Options → Resource Packs** in game, or through your launcher's resource-pack manager. Leaving it disabled does not affect startup; Sodium's interface will remain in English.

Resourcify 1.8.10 and its prerequisite Kotlin for Forge 5.14.0 are installed on the client only, for in-game resource pack management. The server needs neither.

### Enabling shaders

The client includes Sodium, Sodium Extra, Reese's Sodium Options, Iris Shaders, Iris Veil Compat, and Iris & Oculus Flywheel Compat. Put an Iris-compatible shader pack ZIP in the instance's `shaderpacks/` directory and select it under **Options → Video Settings → Shader Packs**. This repository does not bundle shader packs.

Create Aeronautics uses Veil's shader infrastructure. Iris Veil Compat is an alpha release; see the version notes in [INCLUDED-MODS.md](../INCLUDED-MODS.md#version-and-compatibility-notes).

### Custom skins

CustomSkinLoader is installed on the client only. The exported `15.2-Universal` JAR is a universal bootstrap that loads the bundled Common 15.2 at runtime. Its default source list includes Mojang, LittleSkin, BlessingSkin, ElyBy, LocalSkin, MinecraftCapes, OptiFineCape, and other skin sources. For the full list, custom skin sites, and configuration, see the [CustomSkinLoader Wiki](https://github.com/xfl03/MCCustomSkinLoader/wiki). Place local skin files at these paths relative to the instance directory:

| Purpose | Path |
| --- | --- |
| Skin | `CustomSkinLoader/LocalSkin/skins/<username>.png` |
| Cape | `CustomSkinLoader/LocalSkin/capes/<username>.png` |
| Elytra | `CustomSkinLoader/LocalSkin/elytras/<username>.png` |

For compatibility when running CustomSkinLoader and 3D Skin Layers together, see [INCLUDED-MODS.md](../INCLUDED-MODS.md#version-and-compatibility-notes).

## Server

### packwiz-installer automatic sync

Place [packwiz-installer-bootstrap v0.0.3](https://github.com/packwiz/packwiz-installer-bootstrap/releases/download/v0.0.3/packwiz-installer-bootstrap.jar) in the server root and run this before each start:

```bash
java -jar packwiz-installer-bootstrap.jar -g -s server https://raw.githubusercontent.com/DilemmaGX/mini-aeronautics/main/pack.toml
```

`-g` disables the graphical interface; `-s server` installs only the `server` and `both` mods (28 total).

### Using `server.zip` or `server.mrpack`

Download `mini-aeronautics-<version>-server.zip` from the Release, extract it, and merge the contents of `overrides/` into the server root. The archive is filtered for the server installation side and contains no client-only mods. It is a fixed version snapshot; to update, download the new version and overwrite the installed files.

If your server deployment tool supports importing `.mrpack`, you can also use `mini-aeronautics-<version>-server.mrpack`. That file contains only the 28 server and both-side entries with their environment flags and does not embed mod JARs.

### Installing the NeoForge server

In a fresh server directory, run:

```bash
curl -LO https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.269/neoforge-21.1.269-installer.jar
java -jar neoforge-21.1.269-installer.jar --installServer
```

After installing the mods, accept the EULA in `eula.txt`, adjust `server.properties` as needed, and start the server with `run.sh` or `run.bat`.

You can also use the `PACKWIZ_URL` feature of the `itzg/minecraft-server` image; the image's Java and NeoForge versions must match the table above. `server.properties`, whitelists, and world saves are outside packwiz management.

### Additional server configuration

| Mod | Configuration |
| --- | --- |
| Simple Voice Chat | Installed on both client and server. Voice data uses UDP on port `24454` by default. Allow that port in your firewall or cloud security group, or use a modified port and configure clients to match |
| LuckPerms | Server-only; this pack pins 5.4.150 for 1.21.1. The first start creates configuration and permission data. Manage groups and permission nodes through the console or in-game commands. Do not casually revert to 5.4.140 |
| No Chat Reports | Installed on both sides. After the first run, each instance generates configuration under `config/NoChatReports/` |
| Xaero's Minimap / Xaero's World Map | Core features run on the client. This pack installs both sides; the server-side copies provide world identification, server profiles, and usage controls backed by permission systems such as LuckPerms |

To disable online-mode authentication, set `online-mode` to `false` in the server's `server.properties` and also set `enforce-secure-profile` to `false`; restart the server for the change to take effect. This pack does not manage `server.properties`; recheck both values after resetting or updating a hosting panel server.

## Export formats

| File | Internal structure | Use |
| --- | --- | --- |
| `mini-aeronautics-<version>-client.zip` | `manifest.json`, `modlist.html`, `overrides/mods/*.jar`, `overrides/resourcepacks/SodiumTranslations.zip` | Tools supporting CurseForge modpack format, or manual installation of 49 client mods and 1 resource pack |
| `mini-aeronautics-<version>-server.zip` | `manifest.json`, `modlist.html`, `overrides/mods/*.jar` | Manual installation of 28 server mods |
| `mini-aeronautics-<version>-client.mrpack` | `modrinth.index.json` (50 entries, including 1 resource pack); downloaded from Modrinth, not embedded | Launchers supporting Modrinth format; GitHub Release attachment |
| `mini-aeronautics-<version>-server.mrpack` | `modrinth.index.json` (28 entries); mods downloaded from Modrinth, not embedded | Server deployment tools supporting side-specific `.mrpack`; GitHub Release attachment |
| `mini-aeronautics-<version>.mrpack` | `modrinth.index.json` (54 entries, including 1 resource pack); client/server environment flags; not embedded | Universal package uploaded automatically to Modrinth |

The two ZIPs have an empty `files` field, with mod files stored under `overrides/mods/`; the client ZIP also stores the resource pack under `overrides/resourcepacks/`, while the server ZIP contains no resource pack. This is because every mod and resource pack in the pack comes from Modrinth, and `packwiz curseforge export` writes Modrinth files directly into overrides rather than converting them into CurseForge project references. Neither ZIP includes a NeoForge installer.

## Startup checklist

`0.3.0` has been upgraded and started on a Modrinth Hosting NeoForge 1.21.1 dedicated server; all 28 server mods, LuckPerms 5.4.150 initialization, Hard difficulty, and offline authentication mode were confirmed. `0.3.2` adds native NeoForge Just Zoom 3.1.0 and its prerequisite Konkrete 1.9.9 on the client only. It passes local static build validation, and the release workflow rebuilds the same set of artifacts and uploads the universal `.mrpack` to Modrinth; this version has not been deployed separately to Modrinth Hosting, and its server mod set is unchanged from `0.3.0`. Full client, graphics, voice, and gameplay flows have not yet been verified item by item; after a first release or a mod version change, complete this checklist:

- [ ] Create a new client instance with packwiz-installer, `client.mrpack`, or the Modrinth universal `.mrpack`; enter and leave a world.
- [ ] Install and start the server with `server.zip`, `server.mrpack`, or packwiz-installer, and connect a client; confirm that client-only mods such as Sodium and Iris are absent from the server's `mods/` directory.
- [ ] Enable Translations for Sodium in the client's Options → Resource Packs, confirm that the Sodium settings UI shows Simplified Chinese without resource-pack format warnings, and confirm that `resourcepacks/SodiumTranslations.zip` is installed.
- [ ] Confirm that Resourcify 1.8.10 loads on the client with no missing-dependency errors in the log, and that Resourcify and Kotlin for Forge are absent from the server.
- [ ] Confirm that Dynamic Crosshair 9.11, Inventory Profiles Next 2.2.5, libIPN 6.6.3, and Kotlin for Forge 5.14.0 load only on the client with no missing-dependency errors in the log, and that the server does not contain them. Enter a world and check that the crosshair switches correctly between empty hand, block, and entity targets, especially checking HUD and crosshair rendering with ImmediatelyFast installed.
- [ ] Confirm that Just Zoom 3.1.0 and Konkrete 1.9.9 load only on the client with no missing-dependency errors, and that neither is present on the server. Test the zoom keybind and spyglass zoom behavior in a world.
- [ ] Open the advancements screen and confirm that Advancements Reloaded 0.6.1 displays categories, search, and the progress tree correctly, with no Cloth Config missing or version warnings in the log; confirm that it is installed on the client only.
- [ ] In creative mode, test Liteminer 4.8.0's vein mining and tree felling; confirm that Amber 11.7.1 and Konfig 0.10.3 load on both sides; check that Liteminer's own configuration entry is available. This pack does not include the Fabric-only LiteminerConfig+; do not install that add-on on the client.
- [ ] In video settings, confirm that Reese's Sodium Options 2.2.6 renders the Sodium options screen properly and that Sodium Extra 0.9.5's extra options are available, with no Sodium version-mismatch warnings in the log; also run an Iris 1.8.14-beta.1 shader loading test.
- [ ] Open the player inventory and Inventory Profiles Next configuration screen on the client, and verify sorting, auto-refill, and profile switching as expected. To edit Dynamic Crosshair configuration in game, install a 1.21.1-compatible YACL build separately.
- [ ] With Trade Cycling 1.0.23 installed on both client and server, join the server and use the refresh button in the trading screen or the default C key on a villager that has not been traded with; confirm that trades refresh with no mod mismatch warnings on connect.
- [ ] Build and drive a Create Aeronautics vehicle and confirm that Sable sub-levels and moving structures work.
- [ ] Complete a Farmer's Delight planting, harvesting, and cooking flow.
- [ ] Place a Sophisticated Backpack and store, retrieve, and upgrade items; confirm that Sophisticated Core loads on both sides.
- [ ] Enable Iris shaders and inspect Create and Aeronautics vehicle rendering compared with shaders disabled.
- [ ] Look up Create recipes and item uses in REI, confirm that RCIF works, and confirm that vanilla recipe lookup works. Farmer's Delight custom cooking and cutting recipes not appearing is a known limitation.
- [ ] Use Jade to inspect blocks and containers, and confirm that target block identification works on Sable moving structures. Use REI's R/U keys for recipe lookup.
- [ ] Test Simple Voice Chat with two players after allowing UDP `24454` on the server; confirm that LuckPerms has generated its configuration.
- [ ] With No Chat Reports enabled, check chat and reporting screens and confirm that behavior matches server administration expectations.
- [ ] Confirm that Xaero's Minimap displays and records terrain on the client and that M (default key) opens Xaero's World Map; after connecting to this pack's server, confirm that world identification and the server profile load correctly, with no missing-dependency or version warnings in the log.
- [ ] On the client, using a skin-site account or a local file under `CustomSkinLoader/LocalSkin/`, confirm that CustomSkinLoader loads skins, capes, and elytras; with 3D Skin Layers also enabled, check outer-layer skin rendering and record any anomalies.
- [ ] Check the client and server logs and confirm there are no missing-dependency or version-mismatch warnings.

## License

Original content in this repository is licensed under [BSD-3-Clause](../LICENSE.md); third-party mods and resource packs remain under their own licenses. See [Third-party notices](../THIRD-PARTY-NOTICES.md) for Modrinth license declarations and redistribution notes. `.mrpack` files do not distribute mod JARs or resource pack ZIPs; the file-bearing `client.zip` and `server.zip` do not change the licensing status of third-party projects. The Translations for Sodium resource pack in the client ZIP is licensed under CC0-1.0.
