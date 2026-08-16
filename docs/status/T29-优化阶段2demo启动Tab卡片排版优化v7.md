# T29 — fix: 优化阶段2 demo 启动 Tab 卡片排版优化（v7）

- 类型：fix / 原型视觉·布局优化（UI 交付物，不进 git）
- 涉及文件：`ui/优化阶段2/workbench-当前UI快照-demo-v7.html`
- 不计入 feat 清单（属布局/视觉打磨，非新功能；feat 清单仅 F1/F2/F3）

## 背景
用户截图启动 Tab 反馈：卡片排版差——① 按钮太小（原 14–15px，低于 `DESIGN.zh.md` 图标下限 16px）；② 四个动作按钮（star/edit/info-or-open/del）挤在角落、hover 才显，显拥挤；③ 用户设想"按使用频率区分大小"。

## 方向确认（问卷 2026-08-16）
- **不缩放占地**：守护暗色极简 240px 均匀网格节奏；且 `MOTION.zh.md` 禁止对 `width/height/margin/padding` 做过渡动画，缩放只能 0s 硬切，观感差。
- **仅在 240px 单元内做密度分层**（内部字号/信息差异，非占地变化）。
- **按钮放大并常驻**（解决"戳不准 + 拥挤"）。
- **仅启动 Tab**：folder 卡片完全不动（`#tab-launch` 作用域限定）。

## 方案
1. **按钮放大到规范下限**：`#tab-launch` 作用域下 `star/edit/info/del/open` 统一 `width:16px;height:16px;padding:6px`（命中区 28px ≥ tap-target 24px），加 `display:block` 确保尺寸生效；重定位 `top/right` 坐标补偿 padding 偏移（原 14px→8px，edit/info 右 38px）。
2. **详情(info)常驻**：`#tab-launch .card-info{opacity:1}`，不再等 hover；高频(fav)卡连 `card-del` 也常驻，操作更直接。
3. **密度分层（hot = fav）**：`#tab-launch .card.hot .c-name{font-size:17px;font-weight:600}` + `.c-meta{margin-top:8px}`，更突出但**占地不变**（仍 240px 单元）。
4. **JS**：`buildCard` 给 `fav` 卡加 `hot` 类驱动分层。
5. **频率代理**：`loadFav` 默认预置 5 个常用 target（mpv/Chrome/GitHub/Obsidian论坛/Bilibili），仅 demo 写入 `localStorage`，使打开即见「高频区(hot) vs 全部区(普通)」对比；真实后端由用户收藏驱动。

## 待 PM 落回真实前端要点
- 按钮放大属规范修复，建议 PM **全站**统一到 16px + 28px 命中区（不止启动 Tab）。
- 当前 `hot=fav` 用"收藏"代理"频率"；真实使用频率需后端 `entries.json` 补 `usage` 字段 + `core.py` 在 `launchApp/openUrl/openEntry` 时累计（与 F2 的 `note/added` 可合并为一轮 schema 变更），排序改按 `usage` 降序。
- 密度分层仅改内部字号/信息，不动占地，完全符合 `DESIGN.zh.md` 均匀网格铁律。

## 验证
- node 抽 `<script>` 编译 OK。
- grep 确认：`#tab-launch .card.hot`×3、`(fav?' hot':'')` 接入、`v7 示范默认` 写入。
- 未浏览器实渲（沙箱无浏览器），需 PM 本机双击 v7 demo 验收观感。

## 关联
- 前置：T24（视觉规范）/ T27（详情抽屉）/ T28（详情按钮）
- 本工作不进 `localhost/`、不进仓库；demo 文件按约定不纳 git，仅台账提交。
