# mini-aeronautics

A NeoForge modpack managed with [packwiz](https://packwiz.infra.link/), built around Create Aeronautics, Farmer's Delight, Sophisticated Backpacks, Xaero's maps, Liteminer, Advancements Reloaded, Just Zoom, client- and server-side performance mods, custom skins, Iris shaders, and a Simplified Chinese translation resource pack for Sodium. The client and dedicated server share one set of mod metadata, with installation scope separated by the `side` field. The project maintains only the Minecraft 1.21.1 line.

| Item | Current value |
| --- | --- |
| Pack version | `0.3.2` |
| Minecraft | `1.21.1` |
| NeoForge | `21.1.269` |
| Mods and resource packs | 53 mods: 24 on both sides, 25 client-only, 4 server-only; plus 1 client-only resource pack |
| Exports | Client/server ZIPs, universal `.mrpack`, and side-specific `.mrpack` files |
| Project license | BSD-3-Clause; third-party mods retain their own licenses |

For per-mod versions, installation sides, and compatibility limits, see [INCLUDED-MODS.md](INCLUDED-MODS.md).

## Downloads

Pushing a `v*` tag makes the Release workflow create a GitHub Release with the following files:

| File | Format | Contents |
| --- | --- | --- |
| `mini-aeronautics-<version>-client.zip` | CurseForge modpack format | 49 client mods under `overrides/mods/` and 1 resource pack under `overrides/resourcepacks/` |
| `mini-aeronautics-<version>-server.zip` | CurseForge modpack format | 28 server mods, with JARs under `overrides/mods/` |
| `mini-aeronautics-<version>-client.mrpack` | Modrinth modpack format | 50 client installation entries (49 mods and 1 resource pack) with environment flags |
| `mini-aeronautics-<version>-server.mrpack` | Modrinth modpack format | 28 server installation entries with environment flags |
| `SHA256SUMS.txt` | Checksums | SHA-256 digests of the four modpack files above |

The Release also attaches `LICENSE.md` and `THIRD-PARTY-NOTICES.md`. `mini-aeronautics-<version>.mrpack` is the universal package containing all 54 entries (53 mods and 1 resource pack); the same workflow uploads it to Modrinth, and it is not attached separately to the GitHub Release.

The two ZIPs are modpack archives with embedded mod files, not installers. They do not contain a NeoForge installer, launch scripts, EULA, configuration files, or world data. Every `.mrpack` uses a Modrinth download manifest and does not embed mod files. Translations for Sodium is installed to `resourcepacks/SodiumTranslations.zip` but is not enabled automatically; select it manually in game.

## Documentation

| Document | Contents |
| --- | --- |
| [Included mods](INCLUDED-MODS.md) | Mod and resource pack versions, authors, installation sides, purposes, and compatibility notes |
| [Third-party notices](THIRD-PARTY-NOTICES.md) | Modrinth-declared licenses and redistribution notes for 53 mods and 1 resource pack |
| [Installation and startup checklist](docs/installation.md) | Client and server installation, shaders, server configuration, and startup checks |
| [Maintenance and releases](docs/maintenance.md) | Local builds, validation scope, packaged file naming, mod changes, CI, and Modrinth publishing |

## Branding assets

| Purpose | Files |
| --- | --- |
| Dark-background project icon (Modrinth icon) | [icon-dark-512.png](branding/icon-dark-512.png), [icon-dark-1024.png](branding/icon-dark-1024.png) |
| Transparent-background banner (project banner) | [icon-512.png](branding/icon-512.png), [icon-1024.png](branding/icon-1024.png) |
| Editable source | [icon.svg](branding/icon.svg) |

## Verification status

`0.3.2` adds Just Zoom 3.1.0 with its native NeoForge prerequisite Konkrete 1.9.9 on the client only. Its metadata and all five export packages pass local static validation for manifests, installation sides, hashes, and file allowlists. The release workflow rebuilds the same set of artifacts and uploads the universal `.mrpack` to Modrinth. This version is not deployed separately to Modrinth Hosting. The `0.3.0` server package remains deployed on a Modrinth Hosting NeoForge 1.21.1 dedicated server: all 28 server mods load, the LuckPerms 5.4.150 permission handler initializes successfully, and the server stays on Hard difficulty in offline authentication mode. Because `0.3.2` adds only client-side files, the server mod set is unchanged. A real client's GUI, rendering, voice chat, and gameplay flows have not yet been verified item by item; see the [Startup checklist](docs/installation.md#startup-checklist). Documentation-only updates do not change pack metadata and do not require a new version or release.

## License

Original build scripts, workflows, documentation, and packwiz configuration in this repository are licensed under [BSD-3-Clause](LICENSE.md). That license does not apply to third-party mods or resource packs. Modrinth-declared licenses and redistribution notes for the 53 mods and 1 resource pack are listed in [Third-party notices](THIRD-PARTY-NOTICES.md). Seven mods are All-Rights-Reserved, and others use CC-BY-NC-SA-4.0, CC0-1.0, AGPL-3.0-or-later, and several custom licenses. The `.mrpack` files do not embed mod JARs; the file-bearing client and server ZIPs remain subject to each project's terms.

## References

- Documentation structure and release workflow are inspired by [Fabulously Optimized](https://github.com/Fabulously-Optimized/fabulously-optimized).
- The BSD-3-Clause license choice follows [Fabulously Optimized's LICENSE.md](https://github.com/Fabulously-Optimized/fabulously-optimized/blob/main/LICENSE.md).
- The mod list format follows Fabulously Optimized's [Included mods](https://wiki.download.fo/included-mods); see [INCLUDED-MODS.md](INCLUDED-MODS.md) for project and author links.
