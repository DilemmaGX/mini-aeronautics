# mini-aeronautics

基于 [packwiz](https://packwiz.infra.link/) 的 NeoForge 整合包，包含 Create Aeronautics、Farmer's Delight、Sophisticated Backpacks、Xaero 地图、Liteminer、Advancements Reloaded、客户端与服务端性能优化，以及自定义皮肤、Iris 光影和 Sodium 简体中文翻译资源包。客户端与专用服务端共用同一份模组元数据，通过 `side` 字段区分安装范围；项目只维护 Minecraft 1.21.1 这一条版本线。

| 项目 | 当前值 |
| --- | --- |
| 整合包版本 | `0.3.1` |
| Minecraft | `1.21.1` |
| NeoForge | `21.1.269` |
| 模组与资源包 | 51 个模组：双端 24、仅客户端 23、仅服务端 4；另有 1 个仅客户端资源包 |
| 导出包 | 客户端／服务端 zip、通用与按侧 `.mrpack` |
| 项目许可证 | BSD-3-Clause；第三方模组保留各自许可证 |

模组的版本、安装侧和兼容性限制见 [INCLUDED-MODS.md](INCLUDED-MODS.md)。

## 下载

推送 `v*` 标签后，Release 工作流会创建 GitHub Release 并附带以下文件：

| 文件 | 格式 | 内容 |
| --- | --- | --- |
| `mini-aeronautics-<版本>-client.zip` | CurseForge 整合包格式 | 47 个客户端模组（位于 `overrides/mods/`）和 1 个资源包（位于 `overrides/resourcepacks/`） |
| `mini-aeronautics-<版本>-server.zip` | CurseForge 整合包格式 | 28 个服务端模组，jar 位于 `overrides/mods/` |
| `mini-aeronautics-<版本>-client.mrpack` | Modrinth 整合包格式 | 48 个客户端安装条目（47 个模组与 1 个资源包）及其环境标记 |
| `mini-aeronautics-<版本>-server.mrpack` | Modrinth 整合包格式 | 28 个服务端安装条目及其环境标记 |
| `SHA256SUMS.txt` | 校验和 | 上述四个整合包文件的 SHA-256 |

Release 同时附带 `LICENSE.md` 与 `THIRD-PARTY-NOTICES.md`。`mini-aeronautics-<版本>.mrpack` 是包含 52 条完整清单（51 个模组与 1 个资源包）的通用包，由同一工作流上传至 Modrinth，不单独作为 GitHub Release 资产。

两个 zip 是含模组文件的整合包，不是安装器；不包含 NeoForge 安装器、启动脚本、EULA、配置或世界数据。所有 `.mrpack` 均使用 Modrinth 下载清单，不内嵌模组文件。Translations for Sodium 会安装到 `resourcepacks/SodiumTranslations.zip`，但不会被自动启用，需在游戏内手动选择。

## 文档

| 文档 | 内容 |
| --- | --- |
| [包含的模组](INCLUDED-MODS.md) | 模组与资源包版本、作者、安装侧、用途与兼容性说明 |
| [第三方模组许可证说明](THIRD-PARTY-NOTICES.md) | 51 个模组与 1 个资源包在 Modrinth 上声明的许可证与再分发提示 |
| [安装与启动检查](docs/installation.md) | 客户端与服务端安装、光影、服务端配置、启动检查项 |
| [维护与发布](docs/maintenance.md) | 本地构建、校验范围、打包命名、模组变更、CI 与 Modrinth 发布 |

## 品牌资产

| 用途 | 文件 |
| --- | --- |
| 深色背景项目图标（Modrinth icon） | [icon-dark-512.png](branding/icon-dark-512.png)、[icon-dark-1024.png](branding/icon-dark-1024.png) |
| 透明背景头图（项目头图） | [icon-512.png](branding/icon-512.png)、[icon-1024.png](branding/icon-1024.png) |
| 可编辑母版 | [icon.svg](branding/icon.svg) |

## 验证状态

`0.3.1` 是品牌资产补丁版本，模组与资源包清单和 `0.3.0` 相同；其元数据与全部五种导出包已通过本地静态校验，覆盖清单、安装侧、哈希和文件白名单，发布工作流会重建同一组产物并将通用 `.mrpack` 上传至 Modrinth，未单独部署到托管服务器。`0.3.0` 的服务端包已在 Modrinth Hosting 的 NeoForge 1.21.1 专用服务端完成升级与启动：28 个服务端模组正常加载，LuckPerms 5.4.150 权限处理器初始化成功，服务端保持 Hard 难度并以离线验证模式运行。真实客户端的图形界面、渲染、语音与游戏流程尚未逐项验证，检查项见 [安装与启动检查](docs/installation.md#启动检查)。

## 许可证

本仓库原创的构建脚本、工作流、文档与 packwiz 配置按 [BSD-3-Clause](LICENSE.md) 授权；该许可不适用于第三方模组与资源包。51 个模组与 1 个资源包在 Modrinth 上声明的许可证与再分发提示见 [第三方模组许可证说明](THIRD-PARTY-NOTICES.md)。其中 7 个模组为 All-Rights-Reserved，另有 CC-BY-NC-SA-4.0、CC0-1.0、AGPL-3.0-or-later 与多种自定义许可；`.mrpack` 不内嵌模组 JAR，带文件的客户端／服务端 zip 仍分别适用各项目条款。

## 参考

- 文档结构与发布流程参考 [Fabulously Optimized](https://github.com/Fabulously-Optimized/fabulously-optimized)。
- 项目的 BSD-3-Clause 许可证选择参考 [Fabulously Optimized 的 LICENSE.md](https://github.com/Fabulously-Optimized/fabulously-optimized/blob/main/LICENSE.md)。
- 模组列表格式参考 Fabulously Optimized 的 [Included mods](https://wiki.download.fo/included-mods)；各模组作者与项目链接见 [INCLUDED-MODS.md](INCLUDED-MODS.md)。
