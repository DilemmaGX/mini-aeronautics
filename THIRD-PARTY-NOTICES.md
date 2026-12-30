# 第三方模组许可证说明

本文件说明 mini-aeronautics 整合包中 51 个第三方模组和 1 个第三方资源包在 Modrinth 上声明的许可证。数据采集自 Modrinth API（2026-12-30）；许可证可能由原作者更新，升级项目或准备再分发前应以各项目页面为准。

## 适用范围

- 本仓库中由 mini-aeronautics 维护者原创的构建与校验脚本、工作流、文档、packwiz 配置与元数据、命名配置，按 [BSD-3-Clause](LICENSE.md) 授权。
- 第三方模组、资源包及其文件、名称、图标与其他资产不适用本项目的 BSD-3-Clause 许可，仍分别适用下表所列许可证。
- `.mrpack` 只包含 Modrinth CDN 下载地址、哈希与必要的覆盖文件，不分发第三方模组 JAR 或资源包 ZIP；整合包构建出的 `client.zip` / `server.zip` 会原样打包第三方模组 JAR，其中 `client.zip` 另含 `Translations for Sodium` 资源包 ZIP。公开分发这些 ZIP 时，各项目的许可证与再分发条款继续适用。
- 下表的“All-Rights-Reserved”与 `LicenseRef-*` 项目并非 OSI 认可的开源许可证。`LicenseRef-*` 为 Modrinth 上的自定义许可标识，具体条款以对应项目页面与 JAR 内附带文本为准。

## 许可证分布（51 个模组）

| 许可证标识 | 模组数量 |
| --- | ---: |
| `MIT` | 15 |
| `LGPL-3.0-only` | 12 |
| `LGPL-2.1-only` | 1 |
| `AGPL-3.0-or-later` | 2 |
| `LicenseRef-All-Rights-Reserved` | 7 |
| `GPL-3.0-only` | 2 |
| `LicenseRef-tr7zw-Protective-License` | 2 |
| `CC-BY-NC-SA-4.0` | 1 |
| `CC0-1.0` | 1 |
| `GPL-3.0-or-later` | 1 |
| `LGPL-3.0-or-later` | 1 |
| `LicenseRef-Create-Mod-License` | 1 |
| `LicenseRef-Polyform-Shield-1.0.0` | 1 |
| `LicenseRef-PolyForm-Shield-License-1.0.0` | 1 |
| `LicenseRef-Simulated-Project-License` | 1 |
| `Unlicense` | 1 |
| `WTFPL` | 1 |

另有 1 个资源包：`Translations for Sodium`，许可证为 `CC0-1.0`。

## 重点提示

- **All-Rights-Reserved（7 个）**：Sophisticated Core、Sophisticated Backpacks、Simple Voice Chat、Jade Addons、Xaero's Minimap、Xaero's World Map、Trade Cycling。保留所有权利不自动等同于允许再分发；本项目按用户要求生成包含 JAR 的 GitHub Release ZIP，仅改变分发方式，不改变这些模组的授权状态。
- **AGPL-3.0-or-later（2 个）**：Inventory Profiles Next 与 libIPN。再分发或修改这两个项目时，应按许可证履行源代码提供与相同方式共享等义务。
- **Jade** 使用 CC-BY-NC-SA-4.0，包含非商业与相同方式共享条件；如未来进行商业分发，应重新评估或移除该模组。
- **Sodium、Sable** 使用 PolyForm Shield；**Create** 与 **Create Aeronautics** 使用各自的自定义许可；**Entity Culling、3D Skin Layers** 使用 tr7zw Protective License。以项目页面的最新文本为准。
- 本项目的 BSD-3-Clause 许可不覆盖第三方模组，也不表示原作者对本整合包作出认可或担保。

## 核心玩法

| 模组 | Modrinth 项目 | 许可证 |
| --- | --- | --- |
| Create | [LNytGWDc](https://modrinth.com/project/LNytGWDc) | `LicenseRef-Create-Mod-License`（自定义条款） |
| Create Aeronautics | [oWaK0Q19](https://modrinth.com/project/oWaK0Q19) | `LicenseRef-Simulated-Project-License`（自定义条款） |
| Farmer's Delight | [R2OftAxM](https://modrinth.com/project/R2OftAxM) | `MIT` — MIT License |

## 玩法辅助

| 模组 | Modrinth 项目 | 许可证 |
| --- | --- | --- |
| Liteminer | [VTnHoofC](https://modrinth.com/project/VTnHoofC) | `MIT` — MIT License |

## 前置库

| 模组 | Modrinth 项目 | 许可证 |
| --- | --- | --- |
| Sable | [T9PomCSv](https://modrinth.com/project/T9PomCSv) | `LicenseRef-PolyForm-Shield-License-1.0.0`（自定义条款） |
| Sophisticated Core | [nmoqTijg](https://modrinth.com/project/nmoqTijg) | `LicenseRef-All-Rights-Reserved`（自定义条款） |
| Architectury API | [lhGA9TYQ](https://modrinth.com/project/lhGA9TYQ) | `LGPL-3.0-only` — GNU Lesser General Public License v3.0 only |
| Cloth Config API | [9s6osm5g](https://modrinth.com/project/9s6osm5g) | `LGPL-3.0-only` — GNU Lesser General Public License v3.0 only |
| Kotlin for Forge | [ordsPcFz](https://modrinth.com/project/ordsPcFz) | `LGPL-2.1-only` — GNU Lesser General Public License v2.1 only |
| libIPN | [onSQdWhM](https://modrinth.com/project/onSQdWhM) | `AGPL-3.0-or-later` — GNU Affero General Public License v3.0 or later |
| Amber | [vjGZJDu5](https://modrinth.com/project/vjGZJDu5) | `MIT` — MIT License |
| Konfig | [pp7kIrlM](https://modrinth.com/project/pp7kIrlM) | `MIT` — MIT License |

## 存储与背包

| 模组 | Modrinth 项目 | 许可证 |
| --- | --- | --- |
| Sophisticated Backpacks | [TyCTlI4b](https://modrinth.com/project/TyCTlI4b) | `LicenseRef-All-Rights-Reserved`（自定义条款） |

## 交易辅助

| 模组 | Modrinth 项目 | 许可证 |
| --- | --- | --- |
| Trade Cycling | [qpPoAL6m](https://modrinth.com/project/qpPoAL6m) | `LicenseRef-All-Rights-Reserved`（自定义条款） |

## 光影与渲染

| 模组 | Modrinth 项目 | 许可证 |
| --- | --- | --- |
| Sodium | [AANobbMI](https://modrinth.com/project/AANobbMI) | `LicenseRef-Polyform-Shield-1.0.0`（自定义条款） |
| Iris Shaders | [YL57xq9U](https://modrinth.com/project/YL57xq9U) | `LGPL-3.0-only` — GNU Lesser General Public License v3.0 only |
| Iris Veil Compat | [owQyCHo4](https://modrinth.com/project/owQyCHo4) | `LGPL-3.0-only` — GNU Lesser General Public License v3.0 only |
| Iris & Oculus Flywheel Compat | [ndHYMY2K](https://modrinth.com/project/ndHYMY2K) | `CC0-1.0` — Creative Commons Zero v1.0 Universal |
| Sodium Extra | [PtjYWJkn](https://modrinth.com/project/PtjYWJkn) | `LGPL-3.0-only` — GNU Lesser General Public License v3.0 only |
| Reese's Sodium Options | [Bh37bMuy](https://modrinth.com/project/Bh37bMuy) | `MIT` — MIT License |

## 客户端性能

| 模组 | Modrinth 项目 | 许可证 |
| --- | --- | --- |
| ImmediatelyFast | [5ZwdcRci](https://modrinth.com/project/5ZwdcRci) | `LGPL-3.0-or-later` — GNU Lesser General Public License v3.0 or later |
| Entity Culling | [NNAgCjsB](https://modrinth.com/project/NNAgCjsB) | `LicenseRef-tr7zw-Protective-License`（自定义条款） |
| Dynamic FPS | [LQ3K71Q1](https://modrinth.com/project/LQ3K71Q1) | `MIT` — MIT License |

## 内存与运行优化

| 模组 | Modrinth 项目 | 许可证 |
| --- | --- | --- |
| FerriteCore | [uXXizFIs](https://modrinth.com/project/uXXizFIs) | `MIT` — MIT License |
| ModernFix | [nmDcB62a](https://modrinth.com/project/nmDcB62a) | `LGPL-3.0-only` — GNU Lesser General Public License v3.0 only |
| Saturn | [2eT495vq](https://modrinth.com/project/2eT495vq) | `LGPL-3.0-only` — GNU Lesser General Public License v3.0 only |
| Lithium | [gvQqBUqZ](https://modrinth.com/project/gvQqBUqZ) | `LGPL-3.0-only` — GNU Lesser General Public License v3.0 only |

## 服务端世界生成优化

| 模组 | Modrinth 项目 | 许可证 |
| --- | --- | --- |
| Alternate Current | [r0v8vy1s](https://modrinth.com/project/r0v8vy1s) | `MIT` — MIT License |
| Noisium | [KuNKN7d2](https://modrinth.com/project/KuNKN7d2) | `LGPL-3.0-only` — GNU Lesser General Public License v3.0 only |

## 服务端管理与网络

| 模组 | Modrinth 项目 | 许可证 |
| --- | --- | --- |
| Clumps | [Wnxd13zP](https://modrinth.com/project/Wnxd13zP) | `MIT` — MIT License |
| Packet Fixer | [c7m1mi73](https://modrinth.com/project/c7m1mi73) | `MIT` — MIT License |
| Krypton Reno | [JkxWVYwU](https://modrinth.com/project/JkxWVYwU) | `LGPL-3.0-only` — GNU Lesser General Public License v3.0 only |
| LuckPerms | [Vebnzrzj](https://modrinth.com/project/Vebnzrzj) | `MIT` — MIT License |

## 通信与聊天

| 模组 | Modrinth 项目 | 许可证 |
| --- | --- | --- |
| Simple Voice Chat | [9eGKb6K1](https://modrinth.com/project/9eGKb6K1) | `LicenseRef-All-Rights-Reserved`（自定义条款） |
| No Chat Reports | [qQyHxfxd](https://modrinth.com/project/qQyHxfxd) | `WTFPL` — Do What The F*ck You Want To Public License |

## 界面、信息与外观

| 模组 | Modrinth 项目 | 许可证 |
| --- | --- | --- |
| Jade | [nvQzSEkH](https://modrinth.com/project/nvQzSEkH) | `CC-BY-NC-SA-4.0` — Creative Commons Attribution Non Commercial Share Alike 4.0 International |
| Jade Addons | [xuDOzCLy](https://modrinth.com/project/xuDOzCLy) | `LicenseRef-All-Rights-Reserved`（自定义条款） |
| Jade Sable Compat | [jCrJ4iGH](https://modrinth.com/project/jCrJ4iGH) | `MIT` — MIT License |
| REI | [nfn13YXA](https://modrinth.com/project/nfn13YXA) | `MIT` — MIT License |
| REI Create Integration Fix | [7wEDGkiK](https://modrinth.com/project/7wEDGkiK) | `GPL-3.0-or-later` — GNU General Public License v3.0 or later |
| Advancements Reloaded | [tLuRLqpa](https://modrinth.com/project/tLuRLqpa) | `MIT` — MIT License |
| AppleSkin | [EsAfCjCV](https://modrinth.com/project/EsAfCjCV) | `Unlicense` — The Unlicense |
| Detail Armor Bar Reconstructed | [Si9Uim4y](https://modrinth.com/project/Si9Uim4y) | `MIT` — MIT License |
| Model Gap Fix | [QdG47OkI](https://modrinth.com/project/QdG47OkI) | `GPL-3.0-only` — GNU General Public License v3.0 only |
| Xaero's Minimap | [1bokaNcj](https://modrinth.com/project/1bokaNcj) | `LicenseRef-All-Rights-Reserved`（自定义条款） |
| Xaero's World Map | [NcUtCpym](https://modrinth.com/project/NcUtCpym) | `LicenseRef-All-Rights-Reserved`（自定义条款） |
| 3D Skin Layers | [zV5r3pPn](https://modrinth.com/project/zV5r3pPn) | `LicenseRef-tr7zw-Protective-License`（自定义条款） |
| CustomSkinLoader | [idMHQ4n2](https://modrinth.com/project/idMHQ4n2) | `GPL-3.0-only` — GNU General Public License v3.0 only |
| Dynamic Crosshair | [ZcR9weSm](https://modrinth.com/project/ZcR9weSm) | `LGPL-3.0-only` — GNU Lesser General Public License v3.0 only |
| Inventory Profiles Next | [O7RBXm3n](https://modrinth.com/project/O7RBXm3n) | `AGPL-3.0-or-later` — GNU Affero General Public License v3.0 or later |

## 资源包与本地化

| 项目 | 类型 | Modrinth 项目 | 许可证 |
| --- | --- | --- | --- |
| Resourcify | 模组（仅客户端） | [RLzHAoZe](https://modrinth.com/project/RLzHAoZe) | `LGPL-3.0-only` — GNU Lesser General Public License v3.0 only |
| Translations for Sodium | 资源包（仅客户端） | [yfDziwn1](https://modrinth.com/project/yfDziwn1) | `CC0-1.0` — Creative Commons Zero v1.0 Universal |

## 维护

新增或升级模组或资源包时，请核对 Modrinth 项目页以及 JAR／资源包内许可证信息，并同步更新本表。若作者调整许可证，以项目页面最新声明为准。
