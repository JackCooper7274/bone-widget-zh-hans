# SPDX-License-Identifier: GPL-3.0-or-later
"""Simplified Chinese UI translation for the Bone Widget extension (v2.4.0).

Standalone dictionary add-on: it does not modify Bone Widget itself, so updating
Bone Widget will not wipe out the translation. Strings that Blender's official
zh_HANS dictionary already translates are intentionally NOT overridden, because
add-on translation dictionaries apply globally to the whole Blender UI.
"""

import bpy

# English msgid -> Simplified Chinese.
# Every entry is registered in both the default ("*") and "Operator" contexts.
ZH = {
    # ---- panels / menus ----
    "Bone Widget": "骨骼控制器",
    "BoneWidget Addon UI": "骨骼控制器插件界面",
    "Widget Library": "控制器库",
    "Blender Color Sets": "Blender 配色集",
    "Bone Widget Specials": "骨骼控制器更多操作",
    "Color Presets Specials": "配色预设更多操作",
    "Move Panel": "移动面板",

    # ---- main panel buttons ----
    "Create Widget": "创建控制器",
    "Creates a widget for selected bone": "为选中骨骼创建控制器",
    "Edit Widget": "编辑控制器",
    "Edit the widget for selected bone": "编辑选中骨骼的控制器",
    "To bone": "返回骨骼",
    "Return to armature": "返回骨架",
    "Switch back to the armature": "切换回骨架",
    "Symmetrize Shape": "对称形状",
    "Symmetrize to the opposite side ONLY if it is named with a .L or .R (default settings)":
        "对称到另一侧（仅当骨骼以 .L 或 .R 命名时有效，默认设置）",
    "Copy Widget": "复制控制器",
    "Copy Widget to Selected Bones": "复制控制器到选中骨骼",
    "Copy widget from active bone to other selected bones": "将活动骨骼的控制器复制到其他选中骨骼",
    "Match Transforms": "对齐骨骼变换",
    "Match bone transforms": "对齐骨骼变换",
    "Match the widget to the bone transforms": "将控制器对齐到骨骼的变换",
    "Resync Widget Names": "同步控制器名称",
    "Rename the widget objects to match the bone names": "重命名控制器物体，使其与骨骼名称一致",
    "Clear Widget(s)": "清除控制器",
    "Clear Widgets": "清除控制器",
    "Clears widgets from selected pose bones but doesn't remove them from the scene":
        "清除选中姿态骨骼上的控制器，但不会将其从场景中删除",
    "Delete Unused Widgets": "删除未使用的控制器",
    "Delete unused objects in the WGT collection": "删除 WGT 集合中未被使用的物体",
    "Collection Visibilty": "集合可见性",
    "Show/hide the bone widget collection": "显示/隐藏控制器集合",
    "Use Selected Object": "使用所选物体",
    "Add Selected Object as Widget": "将所选物体添加为控制器",
    "Add selected mesh object as widget for all selected bones.\n"
    "This is only available if you have 1 mesh object select and the armature is in Pose Mode.":
        "将所选网格物体作为所有选中骨骼的控制器。\n仅在选中 1 个网格物体且骨架处于姿态模式时可用。",
    "Add selected mesh object as widget for all selected bones.\n"
    "    This is only available if you have 1 mesh object select and the armature is in Pose Mode.":
        "将所选网格物体作为所有选中骨骼的控制器。\n仅在选中 1 个网格物体且骨架处于姿态模式时可用。",

    # ---- create widget redo panel ----
    "Scale to Bone length": "按骨骼长度缩放",
    "Scale Widget to bone length": "按骨骼长度缩放控制器",
    "Use Face Data": "使用面数据",
    "When enabled this option will include the widget's face data (if available)":
        "启用后将包含控制器的面数据（如果有）",
    "Advanced options": "高级选项",
    "Show advanced options": "显示高级选项",
    "Global Size": "整体大小",
    "Slide widget along bone y axis": "沿骨骼 Y 轴滑移控制器",
    "Slide widget along bone xyz axes": "沿骨骼 XYZ 轴滑移控制器",
    "Rotate the widget": "旋转控制器",
    "Set the thickness of a wireframe widget": "设置线框控制器的粗细",
    "Contains Face Data": "包含面数据",
    "No Widgets Found": "未找到控制器",
    "No widgets found": "未找到控制器",

    # ---- library management ----
    "Add Widget to Library": "添加控制器到库",
    "Add New Widget to Library": "添加新控制器到库",
    "Add selected mesh object to Bone Widget Library and optionally Render Thumbnail":
        "将所选网格物体添加到控制器库，并可选择渲染缩略图",
    "Remove Widget from Library": "从库中移除控制器",
    "Remove Widgets": "移除控制器",
    "Remove selected widget object from the Bone Widget Library": "从控制器库中移除所选控制器",
    "Add Custom Image to Widget": "为控制器添加自定义图像",
    "Add a custom image to selected preview panel widget": "为预览面板中选中的控制器添加自定义图像",
    "Select Image": "选择图像",
    "Choose an image...": "选择图像…",
    "Open a Fileselect browser and get the image location": "打开文件浏览器并选择图像位置",
    "Name of custom image": "自定义图像的名称",
    "Render Object as Thumbnail": "将物体渲染为缩略图",
    "Render Widget Thumbnail": "渲染控制器缩略图",
    "Render a wireframe thumbnail of the active object": "为活动物体渲染线框缩略图",
    "Widget Name": "控制器名称",
    "Widget Name:": "控制器名称：",
    "The name of the new widget": "新控制器的名称",
    "Thumbnail": "缩略图",
    "Choose how the widget image is handled": "选择控制器缩略图的处理方式",
    "Auto Render": "自动渲染",
    "Render the widget automatically": "自动渲染控制器缩略图",
    "Use a custom image": "使用自定义图像",
    "Placeholder Image": "占位图",
    "Use the placeholder image": "使用占位图",
    "Wireframe Color": "线框颜色",
    "Wireframe Color:": "线框颜色：",
    "Wireframe Thickness": "线框粗细",
    "Wireframe Thickness:": "线框粗细：",
    "Use Object Color": "使用物体颜色",
    "Save to Current Directory": "保存到当前目录",
    "Resets the thumbnails for all default widgets": "重置所有内置控制器的缩略图",
    "Disable this widget in the library": "在库中禁用此控制器",
    "Disable Built-in Widgets": "禁用内置控制器",
    "Show Disable Widgets Panel": "显示禁用控制器面板",
    "Initializing Disabled Widgets": "正在初始化已禁用的控制器",
    "Filter Mode": "筛选模式",
    "Display all widgets": "显示全部控制器",
    "Display built-in widgets only": "仅显示内置控制器",
    "Display custom widgets only": "仅显示自定义控制器",
    "Enable Widget Filter": "启用控制器筛选",
    "Show widget filter options": "显示控制器筛选选项",
    "Preview Panel": "预览面板",
    "Show thumbnail previews": "显示缩略图预览",

    # ---- import / export ----
    "Import Widget Library": "导入控制器库",
    "Export Widget Library": "导出控制器库",
    "Import Library": "导入库",
    "Export Library": "导出库",
    "Import User Defined Widgets": "导入用户自定义控制器",
    "Export User Defined Widgets": "导出用户自定义控制器",
    "Name of file to be imported": "要导入的文件名",
    "Name of file to be exported": "要导出的文件名",
    "Import Option": "导入选项",
    "If duplicates are found:": "发现重名项时：",
    "Overwrite existing widget": "覆盖已有控制器",
    "Skip widget": "跳过该控制器",
    "Overwrite existing preset": "覆盖已有预设",
    "Skip preset": "跳过该预设",
    "Add/Overwrite": "添加/覆盖",
    "Add or Overwrite existing item": "添加或覆盖已有项",
    "Skip item": "跳过该项",
    "Rename item": "重命名该项",
    "Ask": "询问",
    "Ask user what to do": "询问用户如何处理",
    "Imported Item Summary": "导入项汇总",
    "Display summary of imported Items": "显示导入项汇总",
    "Imported Items": "导入项",
    "Ask user how to handle name collisions from the imported items": "询问用户如何处理导入项的名称冲突",
    "Choose an action:": "选择操作：",
    "Will select all items to be added": "选中所有要添加的项",
    "Unnamed": "未命名",
    "The name of the imported item": "导入项的名称",
    "Choose an option": "选择一个选项",
    "Flip Widgets": "翻转控制器",
    "When enabled all widgets will flip x direction": "启用后所有控制器将沿 X 方向翻转",

    # ---- bone colors ----
    "Clear Bone Color": "清除骨骼配色",
    "Clear Bone Color from selected bones.\n"
    "(Note: Blender will show Edit Bone color in Pose Mode if Pose Bone color is default)":
        "清除选中骨骼的配色。\n（注意：如果姿态骨骼配色为默认，Blender 会在姿态模式下显示编辑骨骼的配色）",
    "Copy Bone Color": "复制骨骼配色",
    "Copy the colors of the active bone to the custom palette above (ignores default colors)":
        "将活动骨骼的配色复制到上方的自定义调色板（忽略默认配色）",
    "Copy the colors of the active bone to the selected bones": "将活动骨骼的配色复制到选中骨骼",
    "Set Bone Color to Widget": "为控制器设置骨骼配色",
    "Add bone color to selected widgets": "为选中的控制器添加骨骼配色",
    "Use Bone Theme Color": "使用骨骼主题色",
    "Apply Bone Theme": "应用骨骼主题色",
    "Copy Color to Palette": "复制配色到调色板",
    "Apply Color Palette": "应用调色板",
    "Apply To Selected Bones": "应用到选中骨骼",
    "Select a Bone Color": "选择骨骼配色",
    "Live Update On": "实时更新已开启",
    "Enable live widget updates": "启用控制器实时更新",
    "Live Update Toggle": "实时更新开关",
    "Toggle live updates in the UI": "在界面中切换实时更新",

    # ---- color set presets ----
    "Add Preset from Theme": "从主题色添加预设",
    "Add Preset from Palette": "从调色板添加预设",
    "Add Preset from Bone": "从骨骼添加预设",
    "Add Preset from Armature": "从骨架添加预设",
    "Add Preset from active Bone": "从活动骨骼添加预设",
    "Add Preset from selected Armature": "从所选骨架添加预设",
    "Adds new preset from the active bone's color palette": "从活动骨骼的调色板添加新预设",
    "Adds new presets from the active bone's color palette": "从所选骨架的骨骼配色添加新预设",
    "Import Color Presets": "导入配色预设",
    "Export Color Presets": "导出配色预设",
    "Import User Defined Color Presets": "导入用户自定义配色预设",
    "Export User Defined Color Presets": "导出用户自定义配色预设",
    "Add color set to presets": "添加配色集到预设",
    "Adds a color set to presets from selected Theme or from custom palette": "从所选主题色或自定义调色板添加配色集到预设",
    "Add a default color set": "添加默认配色集",
    "Adds a default color set to presets": "将一个默认配色集添加到预设",
    "Apply selected color set to selected bones - mode sensitive": "将所选配色集应用到选中骨骼（随当前模式而定）",
    "Adds a bone color set to selected bones": "将骨骼配色集应用到选中骨骼",
    "Remove Selected Color Set": "移除所选配色集",
    "Removes selected color set from the preset list": "从预设列表中移除所选配色集",
    "Lock/Unlock changes to color set presets": "锁定/解锁配色集预设的修改",
    "Locks/Unlocks the ability to save changes to color set items": "锁定/解锁对配色集项的修改保存",
    "Lock ColorSet Color Changes": "锁定配色集的配色修改",
    "Prevent modifying the current color set": "防止修改当前配色集",
    "Move Custom Item": "移动自定义项",
    "Change the position of the selected color set in the list": "调整所选配色集在列表中的位置",
    "Move up": "上移",
    "Move down": "下移",
    "Turn Off ColorSet Save": "关闭配色集保存",
    "Disable automatic saving of color sets": "禁用配色集自动保存",
    "Load Presets on Startup": "启动时加载预设",
    "Load color presets when Blender starts": "Blender 启动时加载配色预设",
    "No new custom color sets found!": "未找到新的自定义配色集！",
    "0 color presets exported!": "已导出 0 个配色预设！",

    # ---- reports / messages ----
    "Please select an object first!": "请先选择一个物体！",
    "Object is not a bone widget": "该物体不是骨骼控制器",
    "There is no widget on this bone.": "该骨骼上没有控制器。",
    "No active bone or object": "没有活动骨骼或物体",
    "Custom image has been added!": "已添加自定义图像！",
    "Select Meshes or Pose bones": "请选择网格或姿态骨骼",
    "Widget name can't be empty!": "控制器名称不能为空！",
    "Error: Unsupported or damaged import file!": "错误：导入文件不受支持或已损坏！",
    "Active bone has no widget": "活动骨骼没有控制器",
    "No Selected bone found": "未找到选中的骨骼",
    "Please select a mesh or curve object as widget": "请选择一个网格或曲线物体作为控制器",
    "No widget data found": "未找到控制器数据",
    "No active object found.": "未找到活动物体。",
    "No 3D Viewport found.": "未找到 3D 视图。",
    "This widget is the Widget Collection": "这是控制器集合本身",
    "0 user defined widgets exported!": "已导出 0 个用户自定义控制器！",
    "Can't find the Widget Collection. Does it exist?": "找不到控制器集合，请确认它是否存在？",

    # ---- add-on preferences ----
    "Enable/Disable panel": "启用/禁用面板",
    "Panels open/closed default behavior": "面板默认展开/折叠状态",
    "Use Rigify Defaults": "使用 Rigify 默认设置",
    "Use the same naming convention for widget creation (disable if you prefer your naming convention)":
        "创建控制器时使用与 Rigify 相同的命名规则（如需使用自己的命名规则请禁用）",
    "Widget Naming Convention:": "控制器命名规则：",
    "Widget Prefix": "控制器前缀",
    "Bone Widget prefix": "控制器前缀",
    "Choose a prefix for the widget objects": "为控制器物体选择一个前缀",
    "Symmetry suffix": "对称后缀",
    "Bone Widget symmetry suffix": "控制器对称后缀",
    "Choose a naming convention for the symmetrical widgets, separate by semicolon.":
        "为对称控制器选择命名规则，多个规则用分号分隔。",
    "Collection name": "集合名称",
    "Bone Widget collection name": "控制器集合名称",
    "Choose a name for the collection the widgets will appear": "为存放控制器的集合选择一个名称",
    "Panel Category": "面板所在标签页",
    "Category to show Bone-Widgets panel": "显示骨骼控制器面板的侧边栏标签页",
    "Set the category to show Bone-Widgets panel:": "设置骨骼控制器面板所在的侧边栏标签页：",
    "Custom Data:": "自定义数据：",
    "Use Default Location": "使用默认位置",
    "When enabled, user widgets and color sets will be saved to extensions/.user/{repository_name}/bone_widget/bone_widget_custom_data":
        "启用后，用户控制器和配色集将保存到 extensions/.user/{repository_name}/bone_widget/bone_widget_custom_data",
    "User Data Location": "用户数据位置",
    "Choose a location where you want to save custom data": "选择保存自定义数据的位置",
    "User Data Directory": "用户数据目录",
    "Choose a directory to store user data": "选择存放用户数据的目录",
    "Select Location for Custom User Data": "选择自定义用户数据的保存位置",
    "Custom Shape Transforms:": "自定义形状变换：",
    "Reset Custom Shape Transforms": "重置自定义形状变换",
    "When enabled, any transforms to the custom shape will be reset to default when adding a new widget. This will force your new widget to display exactly as expected.  This is helpful if editing a rig that has custom bone transformations.":
        "启用后，添加新控制器时会将自定义形状的所有变换重置为默认值，确保新控制器完全按预期显示。在编辑带有自定义骨骼形状变换的绑定时很有用。",
    "Bone Color Behavior:": "骨骼配色行为：",
    "Edit Bone Colors": "编辑骨骼配色",
    "Behavior of Edit Bone colors": "编辑骨骼配色的处理方式",
    "Set the Edit Bone color to the default colors": "将编辑骨骼配色设为默认配色",
    "Use the same colors for both the Edit bones and Pose bones": "编辑骨骼与姿态骨骼使用相同配色",
    "Edit bones and Pose bones will have their own colors": "编辑骨骼与姿态骨骼分别使用各自的配色",
    "Clearing Colors:": "清除配色：",
    "Clear All Bone Color": "清除全部骨骼配色",
    "When enabled, bone colors from Edit mode and Pose mode will be reset to default.  When disabled, only the color from the current mode will be reset":
        "启用后，编辑模式和姿态模式下的骨骼配色都会重置为默认；禁用时只重置当前模式下的配色",
    "Symmetrize Colors:": "对称配色：",
    "Symmetrize Bone Colors": "对称骨骼配色",
    "When enabled, bone colors will be copied when you symmetrize a widget. When disabled, only the shape will be symmetrized":
        "启用后，对称控制器时会一并复制骨骼配色；禁用时只对称形状",
    "Copy Colors:": "复制配色：",
    "Copy Bone Colors": "复制骨骼配色",
    "When enabled, bone colors will be copied when you copy a widget. When disabled, only the shape will be copied":
        "启用后，复制控制器时会一并复制骨骼配色；禁用时只复制形状",
    "Thumbnail Previews:": "缩略图预览：",
    "Display Previews by Default": "默认显示预览",
    "Default Preview State": "默认预览状态",
    "Default state of preview panel": "预览面板的默认状态",
    "Preview Panel Size": "预览面板尺寸",
    "Preview Panel Size:": "预览面板尺寸：",
    "Size of the Preview Panel": "预览面板的尺寸",
    "Preview Popup Size": "预览弹窗尺寸",
    "Preview Popup Size:": "预览弹窗尺寸：",
    "Size of the Preview Popup Thumbnails": "预览弹窗中缩略图的尺寸",
    "Reset Thumbnails:": "重置缩略图：",
    "Panel Order:": "面板顺序：",
    "Panel Index": "面板序号",
}

# Strings Blender already translates officially, but only in the default context,
# while Bone Widget uses them as operator buttons ("Operator" context).
# Reuse Blender's own wording so nothing differs from the official UI.
OPERATOR_ONLY = {
    "Create": "创建",
    "Resync": "重新同步",
    "Select Location": "选择位置",
}


def _build():
    msgs = {}
    for src, dst in ZH.items():
        msgs[("*", src)] = dst
        msgs[("Operator", src)] = dst
    for src, dst in OPERATOR_ONLY.items():
        msgs[("Operator", src)] = dst
    # Blender 4.0+ uses zh_HANS; zh_CN kept for older builds.
    return {"zh_HANS": msgs, "zh_CN": msgs}


_DOMAIN = __package__ or __name__


def register():
    try:
        bpy.app.translations.register(_DOMAIN, _build())
    except ValueError:
        bpy.app.translations.unregister(_DOMAIN)
        bpy.app.translations.register(_DOMAIN, _build())


def unregister():
    try:
        bpy.app.translations.unregister(_DOMAIN)
    except ValueError:
        pass
