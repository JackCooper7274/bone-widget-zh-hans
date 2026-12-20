# Bone Widget 简体中文汉化扩展

为 Blender 热门绑骨插件 **[Bone Widget](https://extensions.blender.org/add-ons/bone-widget/)**（[waylow/boneWidget](https://github.com/waylow/boneWidget)）制作的**独立简体中文汉化扩展**。

### 远程扩展源地址（个人统一扩展源，直接复制填进 Blender）

```text
https://jackcooper7274.github.io/blender/index.json
```

> 网页浏览与拖拽安装入口：<https://jackcooper7274.github.io/blender/>（聚合发布自 [JackCooper7274.github.io](https://github.com/JackCooper7274/JackCooper7274.github.io)，只需添加这一个源即可获取我维护的全部 Blender 扩展与后续更新）

### 特点

- **不修改原插件源码**：通过 Blender 官方 `bpy.app.translations` 接口注册独立词典，官方更新 Bone Widget 不会覆盖汉化。
- **支持 Blender 内一键在线更新**：添加上方远程扩展源后，有新版译文时直接在 Blender 内点「更新」即可。
- **中英文随界面自动切换**：Blender 设为简体中文时自动生效，切回英文看教程时自动恢复原版界面。
- **不污染其他界面**：不覆盖 Blender 官方已内置的通用中文词典，避免影响 Blender 其他区域的翻译。

---

## 版本适配与测试说明

> **注意：本扩展目前仅在 Blender 5.2 LTS 与 Blender 5.3 版本上进行过实机测试。**

| 项目 | 版本 | 适配状态 | 说明 |
|---|---|---|---|
| **Blender** | **5.2 LTS / 5.3** | ✅ 已实机测试通过 | 扩展安装、远程源同步及全部词条均已实测验证 |
| **Blender** | **4.2 LTS ~ 5.1** | ⚠️ 理论兼容（未实测） | 符合 Blender 4.2+ 扩展规范与 `zh_HANS` 翻译机制，但未在这些版本上逐一测试 |
| **Blender** | **4.1 及更早版本** | ❌ 不支持 | 不支持新版 Extension 扩展包格式 |
| **Bone Widget（前置插件）** | **v2.4.0** | ✅ 完整适配 | 需先在官方扩展平台安装原版 [Bone Widget](https://extensions.blender.org/add-ons/bone-widget/) |
| **Bone Widget（其他版本）** | **非 v2.4.0** | ⚠️ 部分适配 | 通用功能可正常汉化，新版新增或改动的词条可能暂未覆盖 |

如果在其他 Blender 版本或新版 Bone Widget 上发现漏翻、错位或安装异常，欢迎提交 Issue 反馈。

---

## 安装指南

### 方式一：添加远程扩展源（推荐，可自动检查更新）

1. 打开 Blender，进入 **编辑 > 偏好设置 > 获取扩展**（`Edit > Preferences > Get Extensions`）。
   - 如果尚未启用联网，请先按页面提示勾选 **允许在线访问（Allow Online Access）**。
2. 点击页面右上角的 **仓库（Repositories）** 下拉按钮，选择 **`+` 添加远程仓库（Add Remote Repository）**。
3. 在 **URL** 一栏粘贴统一远程扩展源地址：
   ```text
   https://jackcooper7274.github.io/blender/index.json
   ```
4. 勾选 **启动时检查更新（Check for Updates on Startup）**，点击 **创建（Create）**。
5. 回到扩展列表，搜索 **Bone Widget 简体中文汉化**，点击 **安装（Install）** 即可。

> **检查界面翻译开关**：进入 **偏好设置 > 界面 > 翻译（Preferences > Interface > Translation）**，确认语言为 **简体中文**，并勾选 **界面（Interface）** 与 **工具提示（Tooltips）**；如需汉化状态栏报错提示，请一并勾选 **报告（Reports）**。

<details>
<summary>命令行一键添加并安装（适合熟悉终端的用户）</summary>

```bash
blender --command extension repo-add jackcooper7274_blender --name "JackCooper 扩展源" --url "https://jackcooper7274.github.io/blender/index.json"
blender --command extension install -s -e bone_widget_zh_hans
```

</details>

### 方式二：网页拖拽安装

直接用浏览器打开 <https://jackcooper7274.github.io/blender/>，把页面里的扩展包链接直接拖进 Blender 窗口确认安装，或下载 `.zip` 后在 **偏好设置 > 获取扩展 > 右上角下拉箭头 > 从磁盘安装...** 中安装。

*(注：通过「从磁盘安装」方式安装的版本不会自动关联远程源检查更新，需要后续自动更新请优先使用方式一。)*

---

## 术语风格与已知限制

- **核心译法**：`Bone Widget` → 骨骼控制器、`Widget` → 控制器、`Widget Library` → 控制器库、`Match Transforms` → 对齐骨骼变换、`Bone Color` / `Color Set` → 骨骼配色 / 配色集（与 Blender 官方术语对齐）。
- **内置形状名保留英文**：如 `Root 1`、`Gear Complex`、`Arrow Double (curved)`、`Paddle (rounded)` 等保留原名，方便对照国内外绑定教程。
- **已知技术限制**：少数由原插件在运行时动态拼接的提示文本（例如 `Imported Items: 3`、`Widget - xxx has been added!`）受限于 Blender 外部翻译字典机制，无法在不修改原插件源码的前提下翻译。

---

## 维护指南：如何随 Bone Widget 本体更新？（3 步速查）

当原版 Bone Widget 发布新版本后：

### 第 1 步：自动扫描新增词条

在本仓库根目录打开 PowerShell，运行：

```powershell
python scripts/diff_strings.py
```

脚本会自动查找本机最新安装的 `bone_widget` 插件和 Blender 官方中文词典，输出所有**新增未翻译的词条**（以及已废弃的旧词条）。

### 第 2 步：补充译文并升级版本号

1. 打开 `bone_widget_zh_hans/__init__.py`，将新增词条及译文补进 `ZH` 字典。
2. 打开 `bone_widget_zh_hans/blender_manifest.toml`，递增 `version`（例如 `"1.0.0"` → `"1.1.0"`），并更新 `tagline` 中的适配版本号。

### 第 3 步：推送并同步总扩展源

```powershell
git add .
git commit -m "Update translations for Bone Widget vX.Y.Z"
git push
```

- 推送后，总扩展源仓库 [JackCooper7274.github.io](https://github.com/JackCooper7274/JackCooper7274.github.io) 会每天自动同步发布。
- 如需**立刻发布**，打开总扩展源的 **Actions → Build and Deploy Unified Blender Extension Repository → Run workflow** 点击运行，约 1 分钟后即可在 Blender 中点击 **检查更新 → 更新** 一键升级。

---

## 许可证

本项目基于 [GNU General Public License v3.0 or later](LICENSE) 开源。本项目为第三方独立翻译扩展，与原版 Bone Widget 作者无隶属关系。
