# Bone Widget 简体中文汉化扩展

为 Blender 热门绑骨插件 **[Bone Widget](https://extensions.blender.org/add-ons/bone-widget/)**（[waylow/boneWidget](https://github.com/waylow/boneWidget)）制作的**独立简体中文汉化扩展**。

- **不修改原插件源码**：通过 Blender 官方 `bpy.app.translations` 接口注册独立翻译词典，官方更新 Bone Widget 不会覆盖汉化。
- **随界面语言自动切换**：Blender 设为简体中文时生效，切回英文时自动恢复原版界面。
- **不覆盖官方通用词典**：尊重 Blender 5.x 原生 `zh_HANS` 词典，避免影响 Blender 其他界面的翻译。
- **当前适配版本**：Bone Widget **v2.4.0**（支持 Blender 4.2 LTS 及以上，已在 Blender 5.2 / 5.3 实测通过）。

---

## 安装方式

### 方式一：添加远程扩展源（推荐，支持 Blender 内一键更新）

1. 打开 Blender，进入 **编辑 > 偏好设置 > 获取扩展**（`Edit > Preferences > Get Extensions`）。
2. 点击右上角的 **仓库（Repositories）** 下拉菜单，选择 **`+` 添加远程仓库（Add Remote Repository）**。
3. 在 **URL** 中填入：
   ```text
   https://jackcooper7274.github.io/bone-widget-zh-hans/index.json
   ```
4. 勾选 **检查更新（Check for Updates on Startup）**，点击创建。
5. 在扩展列表搜索 **Bone Widget 简体中文汉化** 并点击 **安装**。

> 请确保 **偏好设置 > 界面 > 翻译** 中已选择 **简体中文**，并勾选 **界面**、**工具提示**（如需汉化报错信息，请一并勾选 **报告**）。

### 方式二：网页拖拽或本地安装

直接打开本仓库的 GitHub Pages 页面：
<https://jackcooper7274.github.io/bone-widget-zh-hans/>

将页面中的扩展包链接拖进 Blender 窗口，或下载 `.zip` 后通过 **获取扩展 > 右上角下拉箭头 > 从磁盘安装...** 安装即可。

---

## 以后如何随 Bone Widget 本体更新？（3 步速查）

当原版 Bone Widget 发布新版本后：

### 第 1 步：自动扫描新增词条

在本仓库根目录打开终端（PowerShell），运行：

```powershell
python scripts/diff_strings.py
```

脚本会自动定位你电脑里最新安装的 `bone_widget` 插件，打印出所有**新增未翻译的词条**（以及已废弃的旧词条）。

### 第 2 步：补充译文并升级版本号

1. 打开 `bone_widget_zh_hans/__init__.py`，把新词条和中文译文加到 `ZH` 字典中。
2. 打开 `bone_widget_zh_hans/blender_manifest.toml`，把 `version` 调高（例如从 `"1.0.0"` 改为 `"1.1.0"`），顺手更新 `tagline` 中的适配版本号。

### 第 3 步：推送到 GitHub 自动发布

在仓库根目录执行：

```powershell
git add .
git commit -m "Update translations for Bone Widget vX.Y.Z"
git push
```

推送后约 1 分钟，GitHub Actions 会自动重新打包并更新 GitHub Pages 远程扩展源。届时打开 Blender，进入 **偏好设置 > 获取扩展** 点击 **检查更新 → 更新** 即可一键升级！

---

## 说明与限制

- 内置形状名称（如 `Gear Complex`、`Root 1`、`Arrow Double (curved)` 等）默认保留英文。
- 少数运行时动态拼接的提示文本（例如 `Imported Items: 3`、`Widget - xxx has been added!`）受限于 Blender 翻译字典机制无法在不修改原插件源码的前提下翻译。

## 许可证

本项目基于 [GNU General Public License v3.0 or later](LICENSE) 开源。本项目为第三方独立翻译扩展，与原版 Bone Widget 开发者无隶属关系。
