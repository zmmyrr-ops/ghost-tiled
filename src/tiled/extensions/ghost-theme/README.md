# 猛鬼地图主题切换

将完整的 `ghost-theme` 文件夹放在编辑器的 `extensions` 目录，重启后打开 **猛鬼工具集 → 地图主题切换…**。

- 原始主题、秋季地图、冬季地图共用一个面板。浏览页签不会修改地图。点击“应用”切换底图、墙面和地砖，也可以直接点击“一键生成环境装饰”。
- 冬季地图从 SVN 的 `Map_img/themes/winter-formal` 加载素材。沿上、左、右外墙铺积雪，门口留空。室内沿上墙和左右上角放雪堆。覆雪小草沿墙成排生成，综合点缀包含冰块、碎雪、树枝、试管、骨堆和井盖。背景不带四角设备。
- 七种冬季设备为红黄柜、试管桌、毒液桶、灭火器、生化桶、左木箱和右木箱。跨季切换时按对应设备替换图像，保留位置、缩放和镜像。保留锁定层的布局，清除未锁定的自动装饰。没有对应素材的旧手动物件暂时隐藏。
- 切回原始主题会清理季节自动装饰（包括锁定项），隐藏背景和手动摆放物。操作可撤销。三个主题保留 Floor、Road、Collision、床、门和建造区。
- Road 仍随主题切换：有可见像素的图块使用主题图案，完全透明的非空道路格子改用青色备用色块，空格保持为空。切回有道路图案的主题时恢复原图块；保留道路范围、翻转、图层可见性和锁定状态。色块只用于 Road，Ground 和背景不变。
- 秋季页默认收起单项调整；展开后可分别生成草垛、小草、随机点缀和落叶堆。
- 一键生成环境装饰：一次生成草垛、墙根小草、综合随机点缀和室内落叶堆；设备不参与。
- 草垛：将连续外墙合并后排布，只生成上、左、右三侧；末端缩进，不越过墙段；右侧使用原生右侧 PNG。
- 叶堆：按 Floor 和墙体识别上侧墙根、左上和右上角，分别使用正式叶堆 PNG 及像素锚点。房间下边和下角不生成叶堆。
- 小草：沿墙根生成每排 3–5 丛、间距 32 像素的短排。避让门口和设备，丢弃被截成 1–2 丛的残段。
- 随机点缀：碎叶、纸张、树桩、石碑、蘑菇和骨堆统一综合随机生成，随机种子由内部管理，面板只提供密度调整，支持选区。自然大件直立，互相留出间距并避让玩法区域。
- 设备放置：直接选择蓝框参考图中的 7 套设备之一，带设备缩略图，不再提供类别选项。选择设备与缩放，点击“放置一个”，移到地图查看实际大小预览，左键放置一个，成功后自动切回选择工具。H 镜像，Shift 暂停 10 像素吸附，右键或 Esc 结束。之后用选择对象工具拖动、旋转、复制。

手动设备可自由放置，不检查门口、床、建造区、已有设备重叠或地图边界，点击位置不会因避让规则而被拒绝。设备光效使用原 PNG，是纯视觉对象，不改变 Road/Collision。图层锁定仍按编辑器规则生效。

同一季节内重新生成支持撤销/重做，保留锁定项与人工对象；应用原始主题会清理所有季节自动装饰。手动设备默认设置 `ghost.locked=true`（防自动重置，不禁止编辑器拖动）。重置有“未锁定自动装饰”和“全部主题装饰”两种模式。旧版正式素材库会自动升级且保留对象变换；重新点击各生成按钮更新未锁定的旧装饰。

资源会从地图目录及其上级、已引用图集目录和当前项目目录查找，不再限定地图必须放在 Map_model 下。SVN 项目的秋季地图使用 `Map_img/themes/abandoned-formal` 内的拼音图片（如 `zhongjianluoye.png`、`map03overlay.png`）；图块编号、中文标签和默认生成规则读取扩展内置定义，无需在项目内另建主题 TSX 或规则文件。此模式不复制素材、不创建 `ghost-theme-assets-v1`；缺图会提示具体路径，请更新 SVN 素材。重新应用秋季主题会将已有旧主题图集及背景切换到项目图片，保存后使用相对路径，交付时携带项目的 `Map_img`。只有未使用上述项目结构的独立地图仍保留旧版便携素材包机制。

当前支持 100×100 格、有限正交地图和顶层主题图层。背景使用 9 张 1600×1600 散图按 3×3 自动拼满地图，超出部分按整张 4800 画布居中裁切，正方形、横版与竖版地图均可应用。裁切只属于当前地图，不改变共享散图；编辑器显示、保存重开和静态显示导出使用相同裁切范围。

Road 首次需要备用色块时，自动生成 `Map_img/road-walkable-marker-v1.png`（独立地图放在地图旁），保存为相对路径；提交地图时也需提交这张小图片。不会为此生成旧主题素材目录。可单独显示 Road 检查通行范围；查看完整地图时可关闭 Road 可见性。默认显示导出不包含 Road，逻辑仍以空格为 0、非空格为 1。

## 冬季回归测试

使用 SVN 工作副本中的地图 1、16、29 测试一键生成、设备切换、保存重开、长方形裁切与 Road 通行范围。测试只读原图。

```sh
python3 tests/ghost-theme/run_winter.py --tiled /path/to/Tiled.app/Contents/MacOS/Tiled --config-root /path/to/ghost-map-config
```

## 验证

```sh
python3 tests/ghost-theme/run.py --tiled /path/to/Tiled.app/Contents/MacOS/Tiled --config-root /path/to/ghost-config --output /tmp/theme-test.tmx
# 使用未在日常编辑中运行的测试版 app；短暂安装测试扩展并自动清理
python3 tests/ghost-theme/run_ui.py --tiled /path/to/test/Tiled.app/Contents/MacOS/Tiled --config-root /path/to/ghost-config --map /tmp/theme-test.tmx
```

仅包含 Cocoa 插件的发布包可给第二项加 `--platform cocoa`；测试将短暂打开独立窗口并自动退出。

第一项验证素材升级、墙段端点、上下侧规则、短排草、种子、锁定、避让、保存重开与重置；第二项使用真实编辑器实例验证预览、单次放置及自动结束、镜像、门口/重叠/地图外放置、撤销/重做和退出工具。

新设备写入 Props，支持预览、撤销、重置和静态导出；旧地图已有的 Components / Scenes 对象继续兼容。自然随机点缀不出现在设备选择列表。参考图左上蓝框机器缺对应独立素材，暂未收录。


### 秋季背景（2026-10-21）

应用秋季地图时把 9 张背景散图拼成底图。背景已改为无四角装饰版本（2026-10-26），保留 backgroundcorners_01.png～09.png 文件名以兼容已有地图；不再包含四角设备、落叶等组合装饰。再次应用会升级旧地图的背景引用，补齐被清空的背景层，并移除已有的 GhostTheme_Corners 层。秋季墙地图集保留房间地板与墙体，将旧走廊填充和外框设为透明以显示背景；原始主题仍使用原始图集。

### 资源打包与回归

完整复制 ghost-theme 目录（包括 assets），不要只复制 ghost-theme.js。Qbs 构建会递归安装这些文件，Windows 无需另行安装素材包。更新正式素材后执行：

```sh
python3 tests/ghost-theme/bundle_assets.py --config-root /path/to/ghost-config
python3 tests/ghost-theme/run_portable.py --tiled /path/to/test/Tiled.app/Contents/MacOS/Tiled --config-root /path/to/ghost-config
```

资源回归覆盖嵌套目录、中文路径、缺失素材、损坏 TSX、缺失图片、损坏 JSON，以及移动地图与自动补齐素材后重开。主回归同时验证横版、竖版与 40×53 地图的背景像素和显示导出；UI 回归验证裁切撤销/重做。显示导出需配套更新 ghost-config/theme_bake.py，以读取 TMX 中的图片裁切区域。本仓库 dist/ghost-theme/ghost-config/theme_bake.py 提供可直接覆盖的已验证发布副本。

### 项目拼音素材回归

```sh
python3 tests/ghost-theme/run_project_assets.py --tiled /path/to/Tiled.app/Contents/MacOS/Tiled --config-root /path/to/ghost-map-config
```

验证仅有拼音图片且没有主题 TSX/规则文件的项目：新地图生成、旧图集和背景引用迁移、恢复原始主题、保存重开、相对路径，以及缺图时报错且不创建旧素材目录。`run_portable.py` 也验证真实编辑器打开嵌套地图时自动发现项目图片目录。

### Road 透明图块回归

```sh
python3 tests/ghost-theme/run_road.py --tiled /path/to/test/Tiled.app/Contents/MacOS/Tiled --config-root /path/to/ghost-map-config
```

使用地图 16 验证 1466 个道路格子不变、秋季仅替换 958 个透明走廊格子、恢复原图案、撤销/重做、保存重开、部分透明图案与翻转保留，并检查保存的道路二值范围和显示导出配置。
