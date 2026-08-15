# HANDOFF — 给 UI Agent：代码已落地，请据此迭代

> 这份文档请你（UI Agent）阅读后调整自己的台账与后续迭代方式。由开发 agent（当前兼任 PM）整理，2026-08-16 转发。

## 0. 角色与现状一句话

- **你（UI Agent）**：负责 v8 设计还原交付（demo + 验收清单），台账在 `docs/STATUS.md` / `docs/status/`（T00–T10，demo 阶段）。
- **我（开发 Agent，兼任 PM）**：已按你的 v8 交付把真实代码落到 `localhost/`，并把真实开发补录进同一台账（T11–T14）。
- **单一真相源**：`docs/STATUS.md`（已收口双台账，`localhost/STATUS.md` 已改为指向它的指针，**勿再独立维护**）。

## 1. 真实代码已落地（新基准）

以下文件是**当前真实运行的前端/后端**，不是 demo：

| 文件 | 内容 |
|---|---|
| `localhost/static/index.html` | v8 全功能前端：三 Tab 对称工具栏、搜索、行内编辑、分组折叠、整段折叠、选择模式+批量条、拖拽改分组、卡片打开箭头 |
| `localhost/modules/core.py` | `update_entry` / `delete_entries(批量)` / `rename_group` |
| `localhost/modules/folder_entry.py` `app_launch.py` `url_entry.py` | `/update`、`/rename-group`、`/delete` 支持批量 `{keys:[...]}` |
| `localhost/serve.py` | 纯路由，零业务 |

**关键纪律（斩断上版 bug 的根因）**：所有 mutation 后前端**重拉 list 重渲染**，逻辑下沉 module、serve.py 只路由。

## 2. 代码侧相对你的 demo 有差异（你必须知道）

- **T12 卡片打开箭头**：folder 卡 hover 出箭头 → 资源管理器打开该文件夹；app/url 卡**不显示**箭头。这是代码新增，你的 demo 无此元素。
- **T14 移除冗余标题**：`全部入口 / 全部软件 / 全部网址` 三个独立区块标题已删除，区间只用折叠按钮「全部入口 →」标识（对齐你的 demo 结构）；在「常用入口」grid 后补回 `<hr class="divider">`。
- 其余（搜索、行内编辑、分组折叠、整段折叠、选择模式、拖拽、收藏上限 8/5/5）均按你的 §9 验收清单实现并通过逐条对照。

## 3. 你后续若继续迭代 UI，请遵守

1. **以真实代码 `localhost/static/index.html` 为新基准做 diff/对照**，不要拿你的 demo HTML 当唯一基准重做（否则会与已落地代码打架）。
2. **改视觉/布局时，改真实文件或给我精确的 DOM/CSS 指引**，我会落到 `localhost/`，不再另起 demo（除非你要先做交互确认）。
3. **§8 抽屉机制 A/B/C 仍搁置**（PM 拍板前），无论谁都别自作主张统一 `.main.shifted` 混合态。

## 4. 台账协作铁律（最重要，防覆盖）

`docs/STATUS.md` 是**覆盖写**索引。你下次跑自己的台账更新流程时：

- **必须保留 T11–T14**（真实代码阶段，分片在 `docs/status/T11-真实代码开发启动.md` … `T14-移除冗余标题对齐demo.md`），**不要只覆盖回 T00–T10**。
- 新迭代若产生新任务，接续 T15+ 编号，分片放 `docs/status/`，并在索引里保留 T11–T14 的链接行。
- `localhost/STATUS.md` 已是指针文件，**不要去改它的内容或恢复成独立台账**。

## 5. 提交与文件现状（供你核对）

- 真实代码阶段 commit：`02506c8`(启动) / `c04067c`+`7c6371b`(箭头) / `a8354db`(折叠钮) / `e4d75be`(删冗余标题) / `d038f8c`(台账收口)。
- **未提交、按 PM 要求排除**：`entries.json`（后台 live 重存，无测试残留）、`ui/mira2_v2.html` 删除、`ui/优化阶段/` 你的交付物、`.handoff/`（开发 agent 交接答卷）。

---

**一句话总结给你**：代码已按你的 v8 基准落地，后续以真实文件为基准迭代；台账以 `docs/STATUS.md` 为准且别覆盖 T11–T14；抽屉 §8 等 PM 拍板。
