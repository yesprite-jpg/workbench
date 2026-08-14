# Folder Launcher（文件夹入口模块 · 隶属 workbench 独立项目）

> 本项目已从 Obsidian vault 迁出，作为 **`F:\workbench`** 下的独立项目维护。
> Folder Launcher 是 workbench 的**第一个模块**（文件夹入口工作台），后续新功能直接在 `F:\workbench` 下开新子文件夹。

一个本地工作台，把你高频访问的本机文件夹/笔记收敛成一屏直达入口，
解决「Obsidian 侧边栏层级太深、每次点很多下才到目标文件夹」的痛点。

## Language

**入口 (Entry)**：
工作台首页的一张大卡片，对应文件系统中的一个路径（文件夹或文件）；由配置清单定义，不写死。
_Avoid_: 书签、快捷方式

**入口卡片墙 (Entry Card Wall)**：
本工作台的布局形态——每个入口是一张可点击的卡片，点开即直达。
_Avoid_: 看板（此处非拖拽任务板）、仪表盘

**配置清单 (Entry Config / entries.json)**：
用户维护的路径列表文件，每条含 `name`/`path`/`group`；生成器据此烤出 HTML。
_Avoid_: 数据库、云端配置

**生成器 (Generator / generate_launcher.py)**：
读取配置清单、扫描各路径的直接子项、把入口与文件清单烤进单文件 `launcher.html` 的脚本。
新增或变更路径 = 改配置 + 重跑生成器（一条命令）。

**文件清单 (File Manifest)**：
每个入口对应的直接子项列表（名称 / 是否文件夹 / 修改时间 / 打开链接），构建时写入 HTML。
_Avoid_: 实时目录树

**智能打开 (Smart Open)**：
打开动作的路由规则——库内路径用 `obsidian://` 在 Obsidian 打开，库外路径用 `file://` 由系统默认程序/资源管理器打开。
_Avoid_: 统一用浏览器打开

**Vault 根 (Vault Root)**：
Obsidian 知识库根目录 `F:\obsidianTemp\maopao`；其下路径判定为「库内」，走 `obsidian://`。

## 约束（非协商）

- **运行时零本机 IO**：浏览器 `file://` 沙箱读不到本机任意目录；清单在构建时写死，刷新须重跑生成器。
- **单文件零外链**：`launcher.html` 全部 CSS/JS/图标内联，不引任何 CDN/框架；图标用内联 SVG，不用 emoji。
- **统一收口**：本模块所有文件（配置/生成器/产物/文档）只放在 `F:\workbench\`，不散落知识库其他位置。
