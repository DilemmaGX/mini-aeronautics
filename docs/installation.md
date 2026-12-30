# 安装与启动检查

**环境要求：** Minecraft 1.21.1、NeoForge 21.1.269、Java 21。

下文命令使用当前仓库路径 `DilemmaGX/mini-aeronautics`；Fork 后请替换为自己的路径。`pack.toml` 必须可通过 `raw.githubusercontent.com` 公开访问，packwiz-installer 才能自动同步。

## 客户端

### 方式一：packwiz-installer 自动同步

适用于 Prism Launcher 或 MultiMC。每次启动前读取 `main` 分支的 [pack.toml](../pack.toml)，安装 `client` 与 `both` 模组（共 47 个）及 `resourcepacks/` 下的 1 个客户端资源包，跳过服务端专属模组。

1. 新建 Minecraft `1.21.1`、NeoForge `21.1.269` 实例。
2. 从 [packwiz-installer-bootstrap v0.0.3](https://github.com/packwiz/packwiz-installer-bootstrap/releases/download/v0.0.3/packwiz-installer-bootstrap.jar) 下载 bootstrapper，放入实例游戏目录（与 `options.txt` 同级；不同启动器下为 `minecraft` 或 `.minecraft`）。
3. 在启动器的 **设置 → 自定义命令（Settings → Custom commands）** 中启用 **Custom Commands**，在 **启动前命令（Pre-launch command）** 中填写：

   ```text
   "$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/DilemmaGX/mini-aeronautics/main/pack.toml
   ```

4. 启动实例。安装结果跟随 `main` 分支的当前元数据。

### 方式二：导入 `.mrpack`

从 GitHub Release 下载 `mini-aeronautics-<版本>-client.mrpack`，用 Modrinth App 或 Prism Launcher 导入；也可以使用 Modrinth 项目页面（当前为 Unlisted，仅可通过链接访问）中通用 `.mrpack` 对应的版本。两个文件均为固定版本快照；更新版本需重新下载 Release，或从 Modrinth 项目页面安装新版本。

### 方式三：使用 `client.zip`

`client.zip` 是内嵌模组文件的 CurseForge 格式压缩包。先创建 Minecraft `1.21.1` + NeoForge `21.1.269` 客户端实例，再将其中的 `overrides/` 内容合并到实例游戏目录。该压缩包不包含启动器、NeoForge 安装器、配置或世界数据。

### 启用资源包与本地化

客户端包含 Translations for Sodium 资源包，安装位置为 `resourcepacks/SodiumTranslations.zip`。packwiz 与整合包导出不会替你勾选资源包，请在游戏 **选项 → 资源包** 中启用；若使用带资源包管理的启动器，也可以在该启动器内启用。未启用时不影响启动，Sodium 界面仍显示英文。

Resourcify 1.8.10 及其前置 Kotlin for Forge 5.14.0 只安装在客户端，用于在游戏内管理资源包；服务端不需要二者。

### 启用光影

客户端包含 Sodium、Sodium Extra、Reese's Sodium Options、Iris Shaders、Iris Veil Compat 与 Iris & Oculus Flywheel Compat。将兼容 Iris 的光影包 zip 放入实例的 `shaderpacks/`，在游戏 **选项 → 视频设置 → 光影包** 中选择。仓库不分发光影包。

Create Aeronautics 使用 Veil 的着色器基础设施；Iris Veil Compat 为 alpha 版本，其版本说明见 [INCLUDED-MODS.md](../INCLUDED-MODS.md#版本与兼容性说明)。

### 自定义皮肤

CustomSkinLoader 仅安装于客户端。导出的 `15.2-Universal` JAR 是通用引导包，运行时加载内置的 Common 15.2。默认加载列表包含 Mojang、LittleSkin、BlessingSkin、ElyBy、LocalSkin、MinecraftCapes、OptiFineCape 等皮肤源；完整列表、自定义皮肤站及配置方式见 [CustomSkinLoader Wiki](https://github.com/xfl03/MCCustomSkinLoader/wiki)。本地皮肤文件按用途放置于以下路径（相对实例目录）：

| 用途 | 路径 |
| --- | --- |
| 皮肤 | `CustomSkinLoader/LocalSkin/skins/<用户名>.png` |
| 披风 | `CustomSkinLoader/LocalSkin/capes/<用户名>.png` |
| 鞘翅 | `CustomSkinLoader/LocalSkin/elytras/<用户名>.png` |

CustomSkinLoader 与 3D Skin Layers 同时启用时的兼容性说明见 [INCLUDED-MODS.md](../INCLUDED-MODS.md#版本与兼容性说明)。

## 服务端

### packwiz-installer 自动同步

将 [packwiz-installer-bootstrap v0.0.3](https://github.com/packwiz/packwiz-installer-bootstrap/releases/download/v0.0.3/packwiz-installer-bootstrap.jar) 放在服务端根目录，在每次启动前执行：

```bash
java -jar packwiz-installer-bootstrap.jar -g -s server https://raw.githubusercontent.com/DilemmaGX/mini-aeronautics/main/pack.toml
```

`-g` 关闭图形界面；`-s server` 仅安装 `server` 与 `both` 模组（共 28 个）。

### 使用 `server.zip` 或 `server.mrpack`

从 Release 下载 `mini-aeronautics-<版本>-server.zip`，解压后将 `overrides/` 内容合并到服务端根目录。压缩包已按服务端安装侧筛选，不包含仅客户端模组。该方式为固定版本快照，更新版本时需重新下载并覆盖。

如服务端部署工具支持导入 `.mrpack`，也可使用 `mini-aeronautics-<版本>-server.mrpack`。该文件只包含 28 个服务端与双端条目及对应环境标记，不内嵌模组 JAR。

### 安装 NeoForge 服务端

在全新的服务端目录中执行：

```bash
curl -LO https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.269/neoforge-21.1.269-installer.jar
java -jar neoforge-21.1.269-installer.jar --installServer
```

完成模组安装后，接受 `eula.txt` 中的 EULA，按需修改 `server.properties`，再通过 `run.sh` 或 `run.bat` 启动。

也可以使用 `itzg/minecraft-server` 镜像的 `PACKWIZ_URL` 功能；镜像的 Java 与 NeoForge 版本需与上表一致。`server.properties`、白名单和世界存档不属于 packwiz 管理范围。

### 服务端附加配置

| 模组 | 配置 |
| --- | --- |
| Simple Voice Chat | 客户端与服务端均需安装。语音数据使用 UDP，默认端口 `24454`；需在防火墙或云服务器安全组中放行该端口，或使用修改后的端口并同步给客户端 |
| LuckPerms | 仅服务端安装，本包在 1.21.1 上选用 5.4.150。首次启动会生成配置与权限数据，通过控制台或游戏内命令管理组与权限节点；不要随意回退到 5.4.140 |
| No Chat Reports | 客户端与服务端均安装。两端首次运行后会在各自实例的 `config/NoChatReports/` 下生成配置 |
| Xaero's Minimap / Xaero's World Map | 主体功能在客户端运行；本包双端安装，服务端安装用于世界识别、服务端配置档及基于 LuckPerms 等权限系统的使用控制 |

如需关闭正版验证，将服务端 `server.properties` 中的 `online-mode` 改为 `false`，并建议同时将 `enforce-secure-profile` 设为 `false`；保存后重启服务端生效。本包不管理 `server.properties`，托管面板重置服务器后应重新确认这两个值。

## 导出包形式

| 文件 | 内部结构 | 适用范围 |
| --- | --- | --- |
| `mini-aeronautics-<版本>-client.zip` | `manifest.json`、`modlist.html`、`overrides/mods/*.jar`、`overrides/resourcepacks/SodiumTranslations.zip` | 支持 CurseForge 整合包格式的工具或手动安装 47 个客户端模组与 1 个资源包 |
| `mini-aeronautics-<版本>-server.zip` | `manifest.json`、`modlist.html`、`overrides/mods/*.jar` | 手动安装 28 个服务端模组 |
| `mini-aeronautics-<版本>-client.mrpack` | `modrinth.index.json`（48 条，含 1 个资源包）；从 Modrinth 下载，不内嵌 | 支持 Modrinth 格式的启动器、GitHub Release 附件 |
| `mini-aeronautics-<版本>-server.mrpack` | `modrinth.index.json`（28 条）；模组从 Modrinth 下载，不内嵌 | 支持按侧安装 `.mrpack` 的服务端部署工具、GitHub Release 附件 |
| `mini-aeronautics-<版本>.mrpack` | `modrinth.index.json`（52 条，含 1 个资源包）；带客户端／服务端环境标记，不内嵌 | 自动化上传到 Modrinth 的通用包 |

两个 zip 的 `files` 字段为空，模组文件放在 `overrides/mods/`；客户端 zip 另将资源包放在 `overrides/resourcepacks/`，服务端 zip 不含资源包。原因：本包所有模组与资源包均来自 Modrinth，而 `packwiz curseforge export` 会将 Modrinth 文件直接写入 overrides，而不是转换为 CurseForge 项目引用。两个 zip 均不包含 NeoForge 安装器。

## 启动检查

`0.3.0` 已在 Modrinth Hosting 的 NeoForge 1.21.1 专用服务端完成升级与启动，28 个服务端模组、LuckPerms 5.4.150 初始化、Hard 难度与离线验证模式均已确认。`0.3.1` 是品牌资产补丁版本，模组与资源包清单与 `0.3.0` 相同，已通过本地静态构建校验，发布工作流会重建同一组产物并将通用 `.mrpack` 上传至 Modrinth；该版本未单独部署到托管服务器。完整客户端、图形渲染、语音与下列游戏流程尚未逐项验证；首次发布或更换模组版本后，按此清单补全：

- [ ] 使用 packwiz-installer、`client.mrpack` 或 Modrinth 通用 `.mrpack` 新建客户端实例，进入并退出世界。
- [ ] 使用 `server.zip`、`server.mrpack` 或 packwiz-installer 完成服务端安装并启动，客户端可连接；确认服务端 `mods/` 中不存在 Sodium、Iris 等仅客户端模组。
- [ ] 在客户端“选项 → 资源包”中启用 Translations for Sodium，确认 Sodium 设置界面出现中文翻译且无资源包格式警告；确认 `resourcepacks/SodiumTranslations.zip` 已安装。
- [ ] 确认 Resourcify 1.8.10 在客户端正常加载且日志无缺失前置错误，并确认服务端不包含 Resourcify 与 Kotlin for Forge。
- [ ] 确认 Dynamic Crosshair 9.11、Inventory Profiles Next 2.2.5、libIPN 6.6.3 与 Kotlin for Forge 5.14.0 仅在客户端加载，日志无缺失前置错误，且服务端不包含这些模组。进入世界检查准星在空手、方块与实体目标间切换是否正常，并重点确认与 ImmediatelyFast 共存时 HUD 与准星渲染无异常。
- [ ] 打开进度界面，确认 Advancements Reloaded 0.6.1 的分类、搜索与进度树显示正常，日志无 Cloth Config 缺失或版本警告；确认它只安装在客户端。
- [ ] 在创造模式中使用 Liteminer 4.8.0 的批量挖掘与砍树功能，确认 Amber 11.7.1、Konfig 0.10.3 随双端正常加载；检查 Liteminer 自带配置入口是否可用。本包不包含仅 Fabric 的 LiteminerConfig+，不要从客户端安装该附加模组。
- [ ] 在视频设置中确认 Reese's Sodium Options 2.2.6 的 Sodium 选项界面正常显示，Sodium Extra 0.9.5 的附加选项可用，日志无 Sodium 版本不匹配警告；同时保留 Iris 1.8.14-beta.1 光影加载测试。
- [ ] 在客户端打开背包与 Inventory Profiles Next 配置界面，验证物品整理、自动补货与配置切换按预期工作；若需要游戏内编辑 Dynamic Crosshair 配置，另行安装兼容 1.21.1 的 YACL。
- [ ] 在服务端与客户端均安装 Trade Cycling 1.0.23 后连接服务器，对尚未交易过的村民使用交易界面的刷新按钮或默认 C 键，确认交易可刷新且连接无模组不一致警告。
- [ ] 建造并驾驶一架 Create Aeronautics 载具，确认 Sable 子世界与移动结构正常。
- [ ] 完成一次 Farmer's Delight 的种植、收获与烹饪流程。
- [ ] 放置精密背包并完成物品存入、取出与升级安装，确认 Sophisticated Core 被双端正常加载。
- [ ] 启用 Iris 光影并检查 Create 与航空学载具的渲染；与关闭光影时的结果对比。
- [ ] 在 REI 中查询 Create 配方与物品用途，确认 RCIF 生效，并确认原版配方查询正常。Farmer's Delight 自定义烹饪／切割配方不可见属于当前已知限制。
- [ ] 使用 Jade 查看方块与容器信息，并在 Sable 移动结构上确认目标方块识别正确。配方查询使用 REI 的 R/U 键。
- [ ] 由两名玩家测试 Simple Voice Chat，服务端已放行 UDP `24454`；确认 LuckPerms 已生成配置。
- [ ] 启用 No Chat Reports 后检查聊天与举报界面，确认行为符合服务端管理预期。
- [ ] 在客户端确认 Xaero's Minimap 正常显示并记录地形，按 M（默认键位）可打开 Xaero's World Map；连接本包服务端后确认世界识别与服务端配置档加载正常，日志无相关缺失前置或版本警告。
- [ ] 在客户端通过皮肤站账号或 `CustomSkinLoader/LocalSkin/` 中的本地文件，确认 CustomSkinLoader 能加载皮肤、披风与鞘翅；同时启用 3D Skin Layers，检查外层皮肤渲染并记录是否出现异常。
- [ ] 检查客户端与服务端日志，确认没有缺失前置或版本不匹配警告。

## 许可证

本仓库原创内容按 [BSD-3-Clause](../LICENSE.md) 授权，第三方模组与资源包仍适用各自许可证。各项目的 Modrinth 许可证声明与再分发提示见 [第三方模组许可证说明](../THIRD-PARTY-NOTICES.md)。`.mrpack` 不分发模组 JAR 或资源包 ZIP；带文件的 `client.zip` 与 `server.zip` 不改变第三方项目的授权状态；客户端 zip 中的 Translations for Sodium 资源包采用 CC0-1.0。
