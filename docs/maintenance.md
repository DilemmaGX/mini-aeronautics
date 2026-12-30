# 维护与发布

## 工具

- Python 3.11 及以上（CI 使用 3.12）
- [packwiz](https://github.com/packwiz/packwiz)，固定到提交 `170b22d785959dda5876b54b7f16e1b807a57fb6`
- Go（CI 使用当前 stable 版本，用于安装 packwiz）

```powershell
go install github.com/packwiz/packwiz@170b22d785959dda5876b54b7f16e1b807a57fb6
```

确保 `$(go env GOPATH)\bin`（Windows 通常为 `%USERPROFILE%\go\bin`）位于 `PATH`。

## 仓库结构

```text
.
├─ pack.toml                   # 整合包名称、版本、Minecraft 与 NeoForge 版本
├─ index.toml                  # packwiz 生成的文件索引与哈希
├─ mods/*.pw.toml              # 模组版本、下载地址、哈希、filename 与 side
├─ resourcepacks/*.pw.toml      # 资源包版本、下载地址、哈希、filename 与 side
├─ INCLUDED-MODS.md            # 模组版本、安装侧与兼容性说明
├─ THIRD-PARTY-NOTICES.md      # 第三方模组许可证清单与再分发提示
├─ LICENSE.md                  # 项目原创内容的 BSD-3-Clause 许可证
├─ branding/
│  ├─ icon.svg                 # 透明方形 SVG 母版
│  ├─ icon-512.png             # 512px 透明背景头图
│  ├─ icon-1024.png            # 1024px 透明背景头图
│  ├─ icon-dark-512.png        # 512px 深色背景项目图标
│  └─ icon-dark-1024.png       # 1024px 深色背景项目图标
├─ docs/
│  ├─ installation.md          # 安装、服务端配置与启动检查
│  └─ maintenance.md           # 构建、维护与发布
├─ scripts/
│  ├─ validate_pack.py         # 元数据、索引、安装侧与导出包校验
│  ├─ build_dist.py            # 应用命名、刷新索引、构建并校验 zip 与 mrpack 导出
│  ├─ pack_names.py            # 应用打包命名规则并维护版本显示缓存
│  ├─ mod_names.toml           # 每个模组的用途与英文名
│  ├─ mod_versions.json        # 锁定版本的显示版本缓存
│  ├─ publish-modrinth.py      # 调用 Modrinth v2 API 创建版本
│  └─ make_release_notes.py    # 根据上个标签以来的提交生成发布说明
├─ .github/workflows/
│  ├─ ci.yml                   # push 到 main 与 PR 的校验和构建
│  └─ release.yml              # 推送 v* 标签时发布
├─ .packwizignore              # 排除仓库工具与文档，避免进入 overrides
└─ dist/                       # 本地构建产物，不纳入版本控制
```

## 本地构建

命令均在仓库根目录执行：

```powershell
python scripts/pack_names.py
packwiz refresh
python scripts/validate_pack.py
python scripts/build_dist.py
```

`build_dist.py` 会在刷新索引前再次运行命名步骤，并在导出后校验全部产物。输出位于 `dist/`：

```text
dist/
├─ mini-aeronautics-0.3.1-client.zip
├─ mini-aeronautics-0.3.1-server.zip
├─ mini-aeronautics-0.3.1-client.mrpack
├─ mini-aeronautics-0.3.1-server.mrpack
├─ mini-aeronautics-0.3.1.mrpack
└─ SHA256SUMS.txt
```

`SHA256SUMS.txt` 覆盖 GitHub Release 的四个整合包附件（两个 zip、两个按侧 `.mrpack`）。通用 `mini-aeronautics-0.3.1.mrpack` 是上传到 Modrinth 的完整清单，不属于 GitHub Release 附件，也不写入该文件的校验和。GitHub Release 还会附带 `LICENSE.md` 与 `THIRD-PARTY-NOTICES.md`。

`pack_names.py` 首次运行或遇到新锁定版本时访问 Modrinth API，并将显示版本写入 `scripts/mod_versions.json`；该缓存与重命名只覆盖 `mods/`，资源包保留上游 ZIP 文件名。之后 `pack_names.py --check --offline`、`validate_pack.py` 与 CI 校验只读取该缓存。修改模组、资源包或版本后，需同时提交 `.pw.toml`、`index.toml` 与 `scripts/mod_versions.json`。

## 校验范围

`scripts/validate_pack.py` 与 `scripts/build_dist.py` 在以下任一检查失败时以非零状态退出：

- **元数据**：`pack.toml` 的名称、SemVer 版本、Minecraft 与 NeoForge 版本；`index.toml` 与各 `.pw.toml` 的哈希是否最新；51 个模组与 1 个资源包是否全部锁定到 Modrinth 项目、版本与下载地址；`side` 是否与预期集合一致；模组 `filename` 是否符合命名表生成的 `[用途]英文名-版本.jar`，资源包是否为合法的 `.zip` 文件名。
- **客户端 zip**：`manifest.json` 的名称、版本、NeoForge 加载器、`files: []` 与 `overrides` 字段；`overrides/mods/` 是否恰好包含 47 个客户端模组 jar，`overrides/resourcepacks/` 是否恰好包含 `SodiumTranslations.zip`；每个文件的 SHA-512 是否与元数据一致；`modlist.html` 是否列出同一组 48 个条目；是否存在额外文件。
- **服务端 zip**：与客户端 zip 相同的结构校验，模组集合恰好为 28 个 `both` 与 `server` 模组，且不包含资源包或仅客户端模组；出现仅客户端条目会报错。
- **通用 `.mrpack`**：`modrinth.index.json` 的版本与依赖、全部 52 个文件条目（51 个模组与 1 个资源包）、下载地址与哈希，以及 `client`／`server` 环境标记。
- **按侧 `.mrpack`**：从通用清单筛选的独立文件；客户端版恰好包含 48 个条目（47 个模组与 1 个资源包，48 个条目的下载地址与环境标记均校验），服务端版恰好包含 28 个模组条目；同样校验哈希、环境标记与无多余内嵌文件。

单独校验已有导出文件：

```powershell
python scripts/validate_pack.py `
  --client-zip dist/mini-aeronautics-0.3.1-client.zip `
  --server-zip dist/mini-aeronautics-0.3.1-server.zip `
  --mrpack dist/mini-aeronautics-0.3.1.mrpack `
  --client-mrpack dist/mini-aeronautics-0.3.1-client.mrpack `
  --server-mrpack dist/mini-aeronautics-0.3.1-server.mrpack
```

## 打包命名

客户端／服务端 zip 的 `overrides/mods/*.jar` 与 `.mrpack` 文件路径统一使用：

```text
[用途]英文名-版本.jar
```

规则如下：

- **用途**为 2–4 个汉字，例如 `[玩法]`、`[前置]`、`[优化]`、`[光影]`、`[界面]`、`[功能]`、`[安全]`、`[管理]`。每个模组的用途与英文名在 [`scripts/mod_names.toml`](../scripts/mod_names.toml) 中维护。
- **英文名**保留 `&`、撇号与空格，不包含 Windows 文件名非法字符；打包文件名不添加中文译名或中文前缀。
- **版本**由锁定的 Modrinth `version_number` 归一化得到，去除加载器、Minecraft 版本与渠道前后缀，并缓存到 [`scripts/mod_versions.json`](../scripts/mod_versions.json)。自动结果不适用时，可在 `mod_names.toml` 对应条目中设置 `version_override = "..."`。
- `pack_names.py` 只修改 `.pw.toml` 的 `filename`，不修改模组游戏内名称、`name` 字段、下载地址或哈希。`packwiz modrinth update` 会将 `filename` 重置为上游名称，因此更新后需重新运行命名步骤；`build_dist.py` 已自动包含该步骤。

资源包不参与该 JAR 命名规则：`resourcepacks/*.pw.toml` 保留上游 ZIP 文件名（当前为 `SodiumTranslations.zip`），不写入 `mod_names.toml` 或 `mod_versions.json`。`pack_names.py` 只处理 `mods/`，`validate_pack.py` 另外校验资源包的 `.zip` 文件名、安装侧、索引哈希与 Modrinth 下载地址。

检查命名与版本缓存是否同步（不访问网络、不写入文件）：

```powershell
python scripts/pack_names.py --check --offline
```

## 模组变更

```powershell
# 添加并锁定确切版本；依赖由 packwiz 补齐，之后需核对版本与 side
packwiz modrinth add --project-id <项目ID> --version-id <版本ID>

# 删除模组
packwiz remove <模组名或 slug>

# 本地 HTTP 服务，用于测试 packwiz-installer
packwiz serve
```

新增模组的操作顺序：

1. 在 `scripts/mod_names.toml` 中添加用途与英文名；
2. 运行 `python scripts/pack_names.py` 与 `packwiz refresh`；
3. 如为纯客户端或纯服务端模组，将 `mods/*.pw.toml` 的 `side` 改为 `client` 或 `server`；
4. 在 `scripts/validate_pack.py` 的 `EXPECTED_MODS` 中添加项目 ID 与预期安装侧；
5. 更新 `INCLUDED-MODS.md` 中的版本、安装侧、说明与兼容性限制；
6. 核对 Modrinth 项目页与 JAR 内的许可证信息，更新 `THIRD-PARTY-NOTICES.md` 中的许可证表、分布统计与提示；
7. 运行 `python scripts/build_dist.py` 校验全部产物。

新增客户端资源包使用同样的 `packwiz modrinth add --project-id <项目ID> --version-id <版本ID>` 命令，确认元数据写入 `resourcepacks/`，将 `side` 设为 `client`，在 `scripts/validate_pack.py` 的 `EXPECTED_RESOURCEPACKS` 中登记，并更新 `INCLUDED-MODS.md`、`THIRD-PARTY-NOTICES.md` 与计数。当前方案只把资源包安装到实例，不合并 `options.txt`，因此资源包需由玩家在游戏内启用。

`packwiz update --all` 会同时更新全部锁定项。当前包中的 Sable、Sodium、Iris、Sodium Extra、Reese's Sodium Options 与两个兼容模组存在版本约束：Sodium Extra 0.9.5 与 Reese's Sodium Options 2.2.6 锁定 Sodium `0.8.13+mc1.21.1`，更新的 1.21.1 构建要求 Sodium `>=0.8.14` 或 `>=0.8.15`，而当前 Iris 1.8.14-beta.1 依赖 Sodium 0.8.13。更新前需按 [INCLUDED-MODS.md](../INCLUDED-MODS.md#版本与兼容性说明) 评估整组版本。

Advancements Reloaded 的 1.21.1 NeoForge 构建均为 beta，当前锁定 0.6.1；LiteminerConfig+ 仅有 Fabric 构建且 Liteminer 4.8.0 已自带配置，因此不加入本包。Liteminer 4.8.0 的 NeoForge 前置为 Amber 与 Konfig，由 packwiz 自动锁定。

LuckPerms 在 1.21.1 上单独锁定 `5.4.150`（Modrinth 标记为 1.21.4）：`5.4.140` 会在玩家入服时触发 `Invalid player data`，`5.4.158` 与 `5.5.x` 在 1.21.1 上存在启动或命令兼容问题。更新该模组前需先回归玩家入服、权限检查与命令上下文。

`.packwizignore` 用于排除仓库工具与文档。packwiz 会把未忽略、未列入索引的文件作为 overrides 写入导出包；`README.md`、`INCLUDED-MODS.md`、`LICENSE.md`、`THIRD-PARTY-NOTICES.md`、`docs/`、`scripts/` 与 `branding/` 均被排除。校验器还要求 zip 只包含两个根文件、`overrides/mods/` 中的预期 jar 与客户端 zip 的 `overrides/resourcepacks/SodiumTranslations.zip`，任何额外文件都会导致校验失败。如需随包分发配置，应放入明确的 overrides 路径，并同步调整校验逻辑与 `.packwizignore`。

## 许可证与再分发

项目维护者原创的构建脚本、工作流、文档与 packwiz 配置按 [`LICENSE.md`](../LICENSE.md) 中的 BSD-3-Clause 授权。该许可不覆盖第三方模组、JAR、名称、图标或其他资产；这些内容继续适用各自的许可证，完整清单与统计见 [`THIRD-PARTY-NOTICES.md`](../THIRD-PARTY-NOTICES.md)。

- `.mrpack` 只包含 Modrinth 下载清单、哈希与必要覆盖文件，不内嵌第三方模组 JAR 或资源包 ZIP；资源包条目在客户端所需、服务端不受支持。
- `client.zip` 与 `server.zip` 含从 Modrinth CDN 下载的第三方 JAR 原件，`client.zip` 另含 CC0-1.0 的 `Translations for Sodium` 资源包 ZIP。公开分发前需核对各项目条款；当前 51 个模组的清单包含 7 个 All-Rights-Reserved 模组、1 个 CC-BY-NC-SA-4.0 模组、2 个 AGPL-3.0-or-later 模组、PolyForm Shield、Simulated Project License、Create Mod License 与 tr7zw Protective License 等非宽松许可。
- 发布时同时附带 `LICENSE.md` 与 `THIRD-PARTY-NOTICES.md`，不要移除其中的版权与许可提示。新增或升级模组时，许可证变化必须反映到第三方说明中。

## CI

`.github/workflows/ci.yml` 在推送到 `main` 或提交 Pull Request 时运行：

1. 安装 Python 3.12、Go 与固定提交的 packwiz；
2. 执行 `python3 scripts/validate_pack.py`；
3. 执行 `python3 scripts/build_dist.py`，刷新索引并构建、校验全部五种导出包；
4. 检查 `index.toml` 是否存在未提交的差异；
5. 上传 14 天有效的 workflow artifact，包含两个 zip、三个 `.mrpack` 与 `SHA256SUMS.txt`。

## Release

`.github/workflows/release.yml` 在推送 `v*` 标签时运行：

1. 校验标签去掉 `v` 后与 `pack.toml` 中的 `version` 一致；
2. 运行 `scripts/build_dist.py` 构建并校验全部五种导出包；
3. 由 `scripts/make_release_notes.py` 根据上一个标签以来的提交生成发布说明；
4. 创建 GitHub Release，上传客户端 zip、服务端 zip、客户端与服务端 `.mrpack`、`SHA256SUMS.txt`、`LICENSE.md` 与 `THIRD-PARTY-NOTICES.md`；
5. 若 `MODRINTH_TOKEN` 与 `MODRINTH_PROJECT_ID` 均已配置，调用 `POST https://api.modrinth.com/v2/version` 上传通用 `mini-aeronautics-<版本>.mrpack`。未配置时 GitHub Release 仍会发布，Modrinth 步骤跳过并输出 notice。

版本号遵循语义化版本：不改变模组集合与游戏功能的修复、文档、工作流或品牌资产更新提升 patch；新增或调整模组、玩法等向后兼容变更提升 minor；不兼容变更提升 major。例如 `0.3.0` → `0.3.1` 为品牌资产补丁。

Modrinth 仅接收通用 `.mrpack`，不上传两个 zip 或两个按侧 `.mrpack`；按侧文件保留在 GitHub Release。版本类型由标签决定：

| 标签示例 | GitHub Release | Modrinth `version_type` |
| --- | --- | --- |
| `v0.3.1` | 正式发布 | `release` |
| `v0.3.1-beta.1` | 预发布 | `beta` |
| `v0.3.1-alpha.1` | 预发布 | `alpha` |

同一个 Modrinth 版本号不可重复上传。

### 发布新版本

1. 修改 `pack.toml` 的 `version`（例如 `0.3.0` → `0.3.1`）。模组有改动时，先更新 `scripts/mod_names.toml`、`mods/` 与 `scripts/mod_versions.json`；资源包有改动时更新 `resourcepacks/`。运行 `python scripts/pack_names.py` 和 `packwiz refresh`，并提交更新后的 `index.toml`。
2. 提交改动到 `main`，确认 CI 通过。
3. 创建并推送与 `pack.toml` 一致的标签：

   ```bash
   git tag v0.3.1
   git push origin v0.3.1
   ```

4. 等待 Release 工作流完成。

### Modrinth 自动上传配置

1. 在 Modrinth 创建整合包项目（当前项目 `mini-aeronautics` 为 Unlisted，项目许可证为 BSD-3-Clause），在项目设置中记录项目 ID。
2. 在 GitHub 仓库 **Settings → Secrets and variables → Actions → Variables** 新建 `MODRINTH_PROJECT_ID`。
3. 在 Modrinth 的 [Personal Access Tokens](https://modrinth.com/settings/pats) 创建至少具有 `VERSION_CREATE` 权限的 Token，在 GitHub Actions **Secrets** 中新建 `MODRINTH_TOKEN`。

Token 仅保存为 GitHub Secret；工作流只在 `MODRINTH_TOKEN` 与 `MODRINTH_PROJECT_ID` 均存在时执行 Modrinth 上传步骤。
