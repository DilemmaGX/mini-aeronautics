# 包含的模组

> **mini-aeronautics 0.3.1** · Minecraft 1.21.1 · NeoForge 21.1.269

本表列出当前版本锁定的 **51** 个模组和 **1** 个资源包，按主要用途分组。名称链接到 Modrinth 项目页，作者链接到对应的 Modrinth 用户页（RCIF 作者链接到 GitHub）；完整版本号、下载地址与哈希见 [`mods/`](mods/) 与 [`resourcepacks/`](resourcepacks/) 下的 `.pw.toml` 文件。

**安装侧：**“双端”进入客户端与服务端包，“仅客户端”只进入客户端包，“仅服务端”只进入服务端包。当前为双端 **24**、仅客户端 **23**、仅服务端 **4**，客户端包共 **47** 个模组和 **1** 个资源包，服务端包共 **28** 个模组。导出后的 jar 文件名遵循 `[用途]英文名-版本.jar`，对应表见 [`scripts/mod_names.toml`](scripts/mod_names.toml)；资源包保留上游 ZIP 文件名。

各模组在 Modrinth 上声明的许可证与再分发提示见 [第三方模组许可证说明](THIRD-PARTY-NOTICES.md)；项目原创内容的许可证为 [BSD-3-Clause](LICENSE.md)，不适用于第三方模组。

## 核心玩法

| 模组 | 作者 | 版本 | 安装侧 | 说明 |
| --- | --- | --- | --- | --- |
| [Create Aeronautics](https://modrinth.com/mod/create-aeronautics) | [Creators of Aeronautics](https://github.com/Creators-of-Aeronautics) | 1.3.3 | 双端 | Create 航空学扩展，添加飞艇、飞机与汽车等可驾驶载具；发布物内置 Aeronautics、Offroad 与 Simulated |
| [Create](https://modrinth.com/mod/create) | [simibubi](https://modrinth.com/user/simibubi) | 6.0.10 | 双端 | Create 本体，添加基于齿轮、应力与流水线的机械；内置 Flywheel 1.0.6 与 Ponder 1.0.82 |
| [Farmer's Delight](https://modrinth.com/mod/farmers-delight) | [vectorwing](https://modrinth.com/user/vectorwing) | 1.3.4 | 双端 | 扩展农业、食材与烹饪系统，添加作物、厨具与料理 |

## 玩法辅助

| 模组 | 作者 | 版本 | 安装侧 | 说明 |
| --- | --- | --- | --- | --- |
| [Liteminer](https://modrinth.com/mod/liteminer) | [iamkaf](https://modrinth.com/user/iamkaf) | 4.8.0 | 双端 | 按住快捷键批量挖掘相连方块、砍树或按预设形状挖掘；本包安装 NeoForge 版本并附带其自带配置所需的 Amber 与 Konfig |

## 前置库

| 模组 | 作者 | 版本 | 安装侧 | 说明 |
| --- | --- | --- | --- | --- |
| [Sable](https://modrinth.com/mod/sable) | [ryanhcode](https://modrinth.com/user/ryanhcode) | 2.0.6 | 双端 | 移动方块结构（子世界）前置库，内置 Veil |
| [Sophisticated Core](https://modrinth.com/mod/sophisticated-core) | [P3pp3rF1y](https://modrinth.com/user/P3pp3rF1y) | 1.5.56 | 双端 | Sophisticated 系列模组的共享功能库；本包中作为精密背包的必需前置，内置可选的 Create 兼容逻辑 |
| [Architectury API](https://modrinth.com/mod/architectury-api) | [MaxNeedsSnacks](https://modrinth.com/user/MaxNeedsSnacks)、[Juuz](https://modrinth.com/user/Juuz) | 13.0.12 | 仅客户端 | 跨加载器 API；本包中作为 REI 的客户端前置 |
| [Cloth Config API](https://modrinth.com/mod/cloth-config) | [shedaniel](https://modrinth.com/user/shedaniel) | 15.0.166 | 仅客户端 | 配置界面 API；REI 与 Advancements Reloaded 的必需前置，同时供 Dynamic FPS 等客户端模组使用 |
| [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge) | [thedarkcolour](https://modrinth.com/user/thedarkcolour) | 5.14.0 | 仅客户端 | Kotlin 运行时与语言库；本包中作为 Resourcify、Inventory Profiles Next 与 libIPN 的客户端前置，由 packwiz 随 Resourcify 自动锁定 |
| [libIPN](https://modrinth.com/mod/libipn) | [blackd](https://modrinth.com/user/blackd) | 6.6.3 | 仅客户端 | Inventory Profiles Next 的客户端前置库；需要 Kotlin for Forge 加载器版本 `>=5.7`，现有 5.14.0 满足 |
| [Amber](https://modrinth.com/mod/amber) | [iamkaf](https://modrinth.com/user/iamkaf) | 11.7.1 | 双端 | iamkaf 模组共用的运行时与功能库；本包中作为 Liteminer 4.8.0 的必需前置，由 packwiz 自动锁定 |
| [Konfig](https://modrinth.com/mod/konfig) | [iamkaf](https://modrinth.com/user/iamkaf) | 0.10.3 | 双端 | iamkaf 模组共用的配置库；本包中作为 Liteminer 4.8.0 的必需前置，由 packwiz 自动锁定 |

## 存储与背包

| 模组 | 作者 | 版本 | 安装侧 | 说明 |
| --- | --- | --- | --- | --- |
| [Sophisticated Backpacks](https://modrinth.com/mod/sophisticated-backpacks) | [P3pp3rF1y](https://modrinth.com/user/P3pp3rF1y) | 3.26.30 | 双端 | 添加可升级的存储背包与多种功能升级，支持物品快捷存取与背包放置 |

## 交易辅助

| 模组 | 作者 | 版本 | 安装侧 | 说明 |
| --- | --- | --- | --- | --- |
| [Trade Cycling](https://modrinth.com/mod/trade-cycling) | [henkelmax](https://modrinth.com/user/henkelmax) | 1.0.23 | 双端 | 通过交易界面的刷新按钮或默认 C 键重新生成尚未交易过的村民的交易；需要客户端与服务端同时安装 |

## 光影与渲染

| 模组 | 作者 | 版本 | 安装侧 | 说明 |
| --- | --- | --- | --- | --- |
| [Sodium](https://modrinth.com/mod/sodium) | [jellysquid3](https://modrinth.com/user/jellysquid3)、[IMS](https://modrinth.com/user/IMS)、[douira](https://modrinth.com/user/douira) | 0.8.13 | 仅客户端 | 渲染优化，提高帧率并降低帧时间波动；Iris 的必需前置 |
| [Sodium Extra](https://modrinth.com/mod/sodium-extra) | [FlashyReese](https://modrinth.com/user/FlashyReese) | 0.9.5 | 仅客户端 | Sodium 的附加功能与渲染选项；按本包 Sodium 0.8.13 锁定兼容版本，避免破坏 Iris 的版本约束 |
| [Reese's Sodium Options](https://modrinth.com/mod/reeses-sodium-options) | [FlashyReese](https://modrinth.com/user/FlashyReese) | 2.2.6 | 仅客户端 | 重排并改进 Sodium 的视频设置界面；与 Sodium 0.8.13 精确匹配 |
| [Iris Shaders](https://modrinth.com/mod/iris) | [coderbot](https://modrinth.com/user/coderbot)、[IMS](https://modrinth.com/user/IMS) | 1.8.14-beta.1 | 仅客户端 | 光影包加载器，支持 OptiFine 风格光影 |
| [Iris Veil Compat](https://modrinth.com/mod/iris-veil-compat) | [leon-o](https://modrinth.com/user/leon-o) | 0.4.0-alpha | 仅客户端 | 为使用 Veil 的模组（包括 Create Aeronautics）提供 Iris 光影兼容渲染 |
| [Iris & Oculus Flywheel Compat](https://modrinth.com/mod/iris-flw-compat) | [leon-o](https://modrinth.com/user/leon-o) | 2.4.0 | 仅客户端 | 启用光影时保留 Flywheel 的实例化渲染优化 |

## 客户端性能

| 模组 | 作者 | 版本 | 安装侧 | 说明 |
| --- | --- | --- | --- | --- |
| [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast) | [RaphiMC](https://modrinth.com/user/RaphiMC) | 1.6.16 | 仅客户端 | 优化 HUD、文本、物品栏等即时模式渲染 |
| [Entity Culling](https://modrinth.com/mod/entityculling) | [tr7zw](https://modrinth.com/user/tr7zw) | 1.12.3 | 仅客户端 | 跳过被遮挡或不可见实体的渲染 |
| [Dynamic FPS](https://modrinth.com/mod/dynamic-fps) | [juliand665](https://modrinth.com/user/juliand665) | 3.11.4 | 仅客户端 | 窗口失焦、空闲或使用电池时降低帧率 |

## 内存与运行优化

| 模组 | 作者 | 版本 | 安装侧 | 说明 |
| --- | --- | --- | --- | --- |
| [FerriteCore](https://modrinth.com/mod/ferrite-core) | [malte0811](https://modrinth.com/user/malte0811) | 7.0.3 | 双端 | 降低内存占用，客户端与服务端均生效 |
| [ModernFix](https://modrinth.com/mod/modernfix) | [embeddedt](https://modrinth.com/user/embeddedt) | 5.29.2 | 双端 | 改善启动、内存与运行性能，并修复部分上游问题 |
| [Saturn](https://modrinth.com/mod/saturn) | [AbdElAziz](https://modrinth.com/user/AbdElAziz) | 0.1.5 | 双端 | 降低内存占用与垃圾回收压力 |
| [Lithium](https://modrinth.com/mod/lithium) | [jellysquid3](https://modrinth.com/user/jellysquid3)、[2No2Name](https://modrinth.com/user/2No2Name) | 0.15.4 | 双端 | 优化物理、生物 AI、方块刻与流体等游戏逻辑；双端安装同时覆盖单人内置服务端与专用服务端 |

## 服务端世界生成优化

| 模组 | 作者 | 版本 | 安装侧 | 说明 |
| --- | --- | --- | --- | --- |
| [Alternate Current](https://modrinth.com/mod/alternate-current) | [Space Walker](https://modrinth.com/user/Space%20Walker) | 1.9.0 | 仅服务端 | 优化红石粉更新逻辑，降低高频红石装置的服务端开销 |
| [Noisium](https://modrinth.com/mod/noisium) | [Steveplays](https://modrinth.com/user/Steveplays) | 2.3.0 | 仅服务端 | 优化世界生成中的噪声计算，降低新区块生成开销 |

## 服务端管理与网络

| 模组 | 作者 | 版本 | 安装侧 | 说明 |
| --- | --- | --- | --- | --- |
| [Clumps](https://modrinth.com/mod/clumps) | [jaredlll08](https://modrinth.com/user/jaredlll08) | 19.0.0.1 | 仅服务端 | 合并经验球，减少实体与经验拾取处理开销 |
| [Packet Fixer](https://modrinth.com/mod/packet-fixer) | [TonimatasDEV](https://modrinth.com/user/TonimatasDEV) | 3.3.1 | 双端 | 调整数据包、NBT 与超时相关限制，减少连接和同步问题 |
| [Krypton Reno](https://modrinth.com/mod/krypton-fnp) | [4x](https://modrinth.com/user/4x) | 0.2.28.1 | 双端 | NeoForge 网络协议栈优化 |
| [LuckPerms](https://modrinth.com/mod/luckperms) | [lucko](https://modrinth.com/user/lucko) | 5.4.150 | 仅服务端 | 基于权限节点与群组的权限管理；1.21.1 兼容构建的选择见下文 |

## 通信与聊天

| 模组 | 作者 | 版本 | 安装侧 | 说明 |
| --- | --- | --- | --- | --- |
| [Simple Voice Chat](https://modrinth.com/mod/simple-voice-chat) | [henkelmax](https://modrinth.com/user/henkelmax)、[BreadLoaf](https://modrinth.com/user/BreadLoaf)、[Stridey](https://modrinth.com/user/Stridey) | 2.6.22 | 双端 | 近距离语音聊天；服务端默认使用 UDP `24454` |
| [No Chat Reports](https://modrinth.com/mod/no-chat-reports) | [Aizistral](https://modrinth.com/user/Aizistral)、[robotkoer](https://modrinth.com/user/robotkoer) | 2.9.1 | 双端 | 移除聊天消息签名并提供聊天举报控制选项；本包双端安装 |

## 界面、信息与外观

| 模组 | 作者 | 版本 | 安装侧 | 说明 |
| --- | --- | --- | --- | --- |
| [Jade](https://modrinth.com/mod/jade) | [Snownee](https://modrinth.com/user/Snownee) | 15.10.6 | 双端 | 方块与实体信息 HUD；服务端安装后显示容器库存、酿造台燃料和蜂箱蜜蜂数量等数据 |
| [Jade Addons](https://modrinth.com/mod/jade-addons-forge) | [Snownee](https://modrinth.com/user/Snownee) | 6.1.2 | 双端 | Jade 的模组联动扩展；本包使用其 Create 信息与提示支持 |
| [Jade Sable Compat](https://modrinth.com/mod/jade-sable-compat) | [Maks-gaming](https://modrinth.com/user/Maks-gaming) | 1.3.0 | 仅客户端 | 修正 Jade 在 Sable 子世界与移动结构中的目标方块识别和提示框显示 |
| [REI](https://modrinth.com/mod/rei) | [shedaniel](https://modrinth.com/user/shedaniel) | 16.0.799 | 仅客户端 | 配方与物品用途查询界面，使用 R/U 等快捷键 |
| [REI Create Integration Fix (RCIF)](https://modrinth.com/mod/rei-create-integration-fix) | [Peperehobbits](https://github.com/Peperehobbits) | 1.2.1 | 双端 | 恢复 REI 对 Create 配方的读取；按项目元数据双端安装，REI 本体仅客户端 |
| [Advancements Reloaded](https://modrinth.com/mod/advancements-reloaded) | [42atomys](https://modrinth.com/user/42atomys) | 0.6.1 | 仅客户端 | 改进进度界面的分类、搜索、置顶与进度树显示；AdvancementInfo 的续作，要求 Cloth Config API |
| [AppleSkin](https://modrinth.com/mod/appleskin) | [squeek502](https://modrinth.com/user/squeek502) | 3.0.9 | 双端 | 显示饥饿值、饱和度与食物恢复量；服务端安装后饱和度与消耗数据完整 |
| [Detail Armor Bar Reconstructed](https://modrinth.com/mod/detail-armor-bar-reconstructed) | [Coredex](https://modrinth.com/user/Coredex) | 5.0.2 | 仅客户端 | 在盔甲栏 HUD 显示耐久、附魔保护等详细信息；Detail Armor Bar 的 NeoForge 维护分支 |
| [Model Gap Fix](https://modrinth.com/mod/modelfix) | [MehVahdJukaar](https://modrinth.com/user/MehVahdJukaar) | 1.10 | 仅客户端 | 修复 MC-73186 引起的方块与物品模型缝隙 |
| [Dynamic Crosshair](https://modrinth.com/mod/dynamiccrosshair) | [Crendgrim](https://modrinth.com/user/Crendgrim) | 9.11 | 仅客户端 | 根据当前指向的目标切换准星样式，并在没有可交互目标时隐藏准星；NeoForge JAR 内已包含运行库与 API |
| [Inventory Profiles Next](https://modrinth.com/mod/inventory-profiles-next) | [blackd](https://modrinth.com/user/blackd) | 2.2.5 | 仅客户端 | 提供物品栏整理、自动补货与按条件切换库存配置等客户端功能；需要 libIPN 6.6.3 与 Kotlin for Forge 5.14.0 |
| [Xaero's Minimap](https://modrinth.com/mod/xaeros-minimap) | [thexaero](https://modrinth.com/user/thexaero) | 26.6.0 | 双端 | 方块风格小地图，显示周围实体、路径点与洞穴模式；与 World Map 联用时共享地图纹理 |
| [Xaero's World Map](https://modrinth.com/mod/xaeros-world-map) | [thexaero](https://modrinth.com/user/thexaero) | 1.47.0 | 双端 | 全屏自动绘制世界地图，支持缩放、路径点与 Xaero's Minimap 联动；默认按 M 打开 |
| [3D Skin Layers](https://modrinth.com/mod/3dskinlayers) | [tr7zw](https://modrinth.com/user/tr7zw) | 1.12.0 | 仅客户端 | 以立体层渲染玩家皮肤外层 |
| [CustomSkinLoader](https://modrinth.com/mod/customskinloader) | [xfl03](https://modrinth.com/user/xfl03)、[ZekerZhayard](https://modrinth.com/user/zekerzhayard) | 15.2-Universal | 仅客户端 | 从在线皮肤 API 或本地文件加载皮肤、披风与鞘翅纹理；Universal 引导 JAR，运行时加载内置的 Common 15.2 |

## 资源包与本地化

| 项目 | 类型 | 作者 | 版本 | 安装侧 | 说明 |
| --- | --- | --- | --- | --- | --- |
| [Resourcify](https://modrinth.com/mod/resourcify) | 模组 | [DeDiamondPro](https://modrinth.com/user/DeDiamondPro) | 1.8.10 | 仅客户端 | 游戏内浏览、下载并应用资源包，支持通过 Modrinth 管理资源包；依赖 Kotlin for Forge 5.14.0 |
| [Translations for Sodium](https://modrinth.com/resourcepack/translations-for-sodium) | 资源包 | [robotkoer](https://modrinth.com/user/robotkoer)、[FlashyReese](https://modrinth.com/user/FlashyReese) | 9.6.0 | 仅客户端 | Sodium 界面与设置的简体中文翻译；安装为 `resourcepacks/SodiumTranslations.zip`，不会被自动启用，需在游戏内手动选择 |

## 版本与兼容性说明

- **Resourcify 1.8.10 与 Kotlin for Forge 5.14.0。** Resourcify 的 Modrinth 元数据将其标记为仅客户端，并将 Kotlin for Forge 列为必需前置；packwiz 已随 Resourcify 自动锁定该前置。两者只进入客户端包，服务端无需安装。
- **Dynamic Crosshair 9.11、Inventory Profiles Next 2.2.5 与 libIPN 6.6.3。** 三者均为仅客户端模组。Dynamic Crosshair 的 NeoForge JAR 自带 `dynamiccrosshair-api` 与 `libbamboo`，其 `neoforge.mods.toml` 没有必需依赖，因此不安装 Fabric API 或 Connector；Modrinth 上该 NeoForge 版本列出的 Fabric API 依赖属于跨加载器元数据，不适用于纯 NeoForge 环境。项目说明提示 Dynamic Crosshair 可能与 ImmediatelyFast 出现问题，本包已包含 ImmediatelyFast 1.6.16，需在客户端实机检查准星与 HUD 渲染。依赖 YetAnotherConfigLib 的游戏内配置界面未安装，Cloth Config 不能替代；不安装 YACL 不影响模组本体加载。
- **Inventory Profiles Next 2.2.5 的前置。** JAR 元数据要求 libIPN `[6.6.3,6.7)` 与 Kotlin for Forge 加载器 `>=5.7`；本包固定 libIPN 6.6.3 与 Kotlin for Forge 5.14.0，均满足要求。Fabric 侧 2.2.6 不是 NeoForge 构建，因此当前锁定 NeoForge 2.2.5。Inventory Profiles Next、libIPN 与 Kotlin for Forge 只进入客户端包。
- **Advancements Reloaded 0.6.1。** 该版本的 NeoForge JAR 要求 Cloth Config API `[15.0.0,)`，本包已有 15.0.166，满足要求；项目环境标记为仅客户端，因此只进入客户端包。Advancements Reloaded 的 1.21.1 NeoForge 构建目前均为 beta，本包锁定其中最新的 0.6.1；升级前需重新检查对 Cloth Config 的版本约束。
- **Liteminer 4.8.0、Amber 11.7.1 与 Konfig 0.10.3。** Liteminer 4.8.0 的 JAR 元数据要求 NeoForge `>=21.1.62`、Amber `[11.7.1+1.21.1,12.0.0)` 与 Konfig `[0.10.3+1.21.1,)`，本包使用 NeoForge 21.1.269、Amber 11.7.1 与 Konfig 0.10.3，均满足并由 packwiz 自动锁定。项目页正文仍提到 Architectury API 与 Forge Config API Port，但这两个 4.8.0 构建的实际 JAR 与 Modrinth 依赖均不再要求它们；本包现有 Architectury API 仅作为 REI 的客户端前置。Liteminer 为双端功能模组，因此进入两侧导出包。
- **LiteminerConfig+ 未包含。** `LiteminerConfig+` 在 Modrinth 上的全部 21 个版本均为 Fabric 构建，最新 1.21.1 版本仍依赖 Fabric API，没有 NeoForge 构建，无法加入当前 NeoForge 包。Liteminer 4.8.0 自身已包含基于 Konfig 的客户端配置类与设置界面入口，且已随包安装 Amber 与 Konfig；不再为了一个仅 Fabric 的附加配置模组引入 Connector 与 Fabric API 兼容层。
- **Trade Cycling 1.0.23。** 项目元数据与 JAR 均要求客户端和服务端同时安装，本包按双端配置；它没有必需前置，Modrinth 上列出的 Visible Traders 是可选联动，未包含。不要只更新一侧，否则连接时会出现模组缺失或版本不一致。默认刷新快捷键为 C，可在游戏内按键设置中修改。
- **Translations for Sodium 9.6.0 是资源包而非模组。** 它依赖 Sodium（已在包内），项目环境标记为仅客户端。packwiz 将其安装到 `resourcepacks/SodiumTranslations.zip`，但不会修改 `options.txt` 或自动启用它；请在游戏内“选项 → 资源包”中启用。未启用时不影响游戏启动与其他模组，Sodium 界面仍为英文。
- **Create Aeronautics 1.3.3** 的发布物已包含 Aeronautics、Offroad 与 Simulated；依赖 Create 6.0.10 与 Sable 2.0.x。
- **渲染栈由多个相互约束的版本组成。** Create Aeronautics 1.3.3 要求 Sable 2.0.x。Sable 2.0.7 要求 Sodium `>=0.8.14-beta.3`，而 Iris 1.8.14-beta.1 依赖 Sodium 0.8.13，因此当前锁定 Sable 2.0.6 与 Sodium 0.8.13。Iris Veil Compat 0.4.0-alpha 的说明列出的组合为 Sodium 0.8.13、Sable 2.0.6、Iris 1.8.14-beta.1、Flywheel 1.0.6 与 Iris & Oculus Flywheel Compat 2.4.0。Sodium Extra 0.9.5 与 Reese's Sodium Options 2.2.6 的 JAR 均要求 Sodium 精确匹配 `0.8.13+mc1.21.1`；Sodium Extra 0.9.6、0.9.7 分别要求 Sodium `>=0.8.14`、`>=0.8.15`，Reese's Sodium Options 2.2.7 及之后的 1.21.1 版本同样要求 `>=0.8.14`，因此未选用。更新上述任一渲染组件时需作为一组评估并重新构建。
- **Create × Farmer's Delight 联动未包含。** 当前仅有 Farmer's Delight 本体，未包含 Create: Central Kitchen、Create: Dragons Plus 或其他 Create × Farmer's Delight 联动模组。
- **Sophisticated Backpacks 3.26.30 与 Sophisticated Core 1.5.56。** 背包的唯一必需前置是 Sophisticated Core，两者均要求 NeoForge `>=21.1.229` 与 Minecraft 1.21.1，当前 NeoForge 21.1.269 满足要求。Core 内置可选的 Create 兼容 Mixin，仅在检测到 Create 时启用。Modrinth 上列出的可选依赖 Curios API、JEI、Sawmill、Chipped、Crafting Tweaks、Item Borders 与 TrashSlot 均未安装；本包使用 REI 替代 JEI，Curios 槽位联动需另行添加 Curios API。
- **REI 的兼容范围。** Create 配方通过 RCIF 接入 REI。Farmer's Delight 1.3.4 的配方集成面向 EMI 与 JEI，REI 16.0.799 不识别其自定义烹饪锅与砧板配方；截至 2026-12-30，未在 Modrinth 找到对应的 Farmer's Delight REI 插件。Jade 的 3/4 配方查看热键需要 JEI；本包使用 REI 的 R/U 键查看配方与用途。
- **安装侧依据。** Alternate Current、Noisium 与 LuckPerms 的项目元数据标明客户端不受支持，仅进入服务端包；Clumps 为可选双端模组，因经验合并仅在服务端生效而仅放入服务端包。Lithium 在双端均有效，客户端侧用于单人游戏内置服务端。Architectury API 与 Cloth Config API 在本包中只服务于客户端 REI 与客户端配置。RCIF 的项目元数据要求双端安装，因此服务端包包含 RCIF、不包含 REI 本体。
- **Xaero 地图模组。** Xaero's Minimap 26.6.0 与 Xaero's World Map 1.47.0 的主体功能在客户端运行；服务端安装用于世界识别、服务端配置档及基于 LuckPerms 等权限系统的使用控制，因此本包按双端安装。两者相互联动且均无必需前置；Modrinth 上的可选依赖 Open Parties and Claims 不包含在本包中。
- **Simple Voice Chat 2.6.22。** 当前 1.21.1 NeoForge 版本中选用的稳定版；2.6.28 为 beta。客户端与服务端均需安装，服务端默认监听 UDP `24454`。
- **LuckPerms 5.4.150 的 1.21.1 兼容选择。** 5.4.140-neoforge 在 NeoForge 1.21.1 上存在玩家数据加载失败问题，入服时会返回 `Invalid player data`；上游问题 `LuckPerms/LuckPerms#4259` 中，维护者更新了构建的版本标记，并有用户报告 5.4.150-neoforge 可正常入服。该构建在 Modrinth 上标记的 Minecraft 版本为 1.21.4，因此未出现在 1.21.1 的默认筛选结果中；本包显式锁定它。5.4.158 与 5.5.x 的 1.21.1 兼容性更差，不应直接替换；升级前需回归玩家入服、权限检查与命令上下文。
- **No Chat Reports 2.9.1。** 双端安装，移除聊天消息签名并关闭客户端聊天举报相关功能；配置文件位于 `config/NoChatReports/`。
- **CustomSkinLoader 15.2-Universal（0.3.0 沿用）与 3D Skin Layers。** CustomSkinLoader 已包含在 0.2.0 中，0.3.0 沿用同一锁定版本，不重复添加。其 Universal JAR 是适用于 Forge、NeoForge、Fabric 与 Quilt 的通用引导包，运行时加载内置的 `CustomSkinLoader-Common.jar`；NeoForge 元数据版本为 15.2，要求 NeoForge `>=20.5`、Minecraft `>=1.20.5`。3D Skin Layers 的兼容表将 CustomSkinLoader 标为部分支持，并指向兼容桥接模组 [SkinLayers3D-CustomSkinLoader-Bridge](https://modrinth.com/mod/skinlayers3d-customskinloader-bridge)；该桥接模组目前只提供 Minecraft 1.21.4 与 1.21.5 构建，项目说明称相关冲突自 1.21.4 起出现，1.21.1 没有对应构建，因此本包不包含该桥接模组。两者在 1.21.1 上同时启用时的渲染表现尚未经过运行时验证，需按安装检查清单确认。
- **不包含光影包。** 客户端包含 Sodium、Sodium Extra、Reese's Sodium Options、Iris 及两个兼容模组；光影包需另行放入实例的 `shaderpacks/` 目录。Sodium Extra 的可选 Greenlight 未安装，Reese's Sodium Options 的可选 Controlify 未安装；不兼容的 Sodium Options API 不在包内。

版本与依赖信息取自 Modrinth 项目元数据（整理日期 2026-12-30）。`0.3.1` 是品牌资产补丁版本，模组与资源包清单与 `0.3.0` 相同；该版本的元数据与导出包已通过本地静态校验，发布工作流会重建同一组产物并将通用 `.mrpack` 上传至 Modrinth，未单独部署到托管服务器。`0.3.0` 已在 Modrinth Hosting 的 NeoForge 1.21.1 专用服务端完成升级与启动，28 个服务端模组、LuckPerms 5.4.150 权限处理器、Hard 难度与离线验证模式均已确认。完整客户端、渲染、语音与游戏流程仍待按 [安装与启动检查](docs/installation.md#启动检查) 验证。

---

分类与表格格式参考 Fabulously Optimized 的 [Included mods](https://wiki.download.fo/included-mods)。
