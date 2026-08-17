# T48 — 待办删除按钮常驻 + 每个 Tab 旁 hover 导入导出按钮

## 需求来源

用户基于当前 UI 截图提出两点：

1. 待办 Tab 的每条记录需要有一个删除按钮（截图中已用黄框标出行末 X）。
2. 每个 Tab（文件夹 / 启动 / 待办）旁边增加导入、导出按钮，默认隐藏，鼠标 hover 到 Tab 上再出现；用于随时备份/恢复该 Tab 的数据，避免工作台改动导致路径记录与待办事项丢失。

## 实现

### 1. 待办删除按钮

`localhost/static/index.html` 原本已有 `.t-del` 删除按钮，但默认 `opacity:0`，仅在 hover 行时才显示，用户不易发现。改为始终可见：

```css
/* 修改前 */
.t-del{font-size:14px;color:var(--muted);cursor:pointer;opacity:0}
.todo-item:hover .t-del{opacity:1}

/* 修改后 */
.t-del{font-size:14px;color:var(--muted);cursor:pointer}
```

`renderTodo()` 中已绑定 `delTodo(it.id)`，后端 `/api/todo/delete` 已存在且工作正常。

### 2. Tab 旁 hover 导入导出按钮

在侧边栏导航 `.nav-item` 内部追加 `.nav-actions` 容器，包含两个 `14px` 的 line-icon 按钮：

- 导出：调用 `/api/export?tab=<tab>`，前端生成 Blob 并触发下载 `workbench-<tab>-YYYY-MM-DD.json`。
- 导入：创建隐藏 `<input type="file" accept=".json,application/json">`，读取后取 `data.items`（或直接数组），POST 到 `/api/import?tab=<tab>`，成功后 `refreshAll()`。

样式上保持现有暗色极简设计：

- `.nav-actions` 绝对定位在 `.nav-item` 右侧，默认 `opacity:0`。
- `.nav-item:hover .nav-actions` 变为 `opacity:1`，过渡 120ms。
- `.nav-label` 留 `44px` 右侧内边距，避免文字与按钮重叠。
- 图标颜色默认 `var(--muted)`，hover 转 `var(--text)`。

新增图标：

- `ICON.export`：向上箭头 + 托盘（upload）。
- `ICON.import`：向下箭头 + 托盘（download）。

事件处理注意：`.nav-item` 点击切换 Tab，但点击按钮时通过 `ev.target.closest('.nav-action-btn')` 排除，并 `stopPropagation` 防止触发 Tab 切换。

## 后端接口

复用 T44 已实现的 `localhost/modules/backup.py`：

- `GET /api/export?tab=folder|launch|todo`
- `POST /api/import?tab=folder|launch|todo`

导出/导入映射：

| Tab | 数据源 | 说明 |
|---|---|---|
| folder | `entries.json` 中 `type is None or type=='path'` 的条目 | 保留 name/path/group |
| launch | `entries.json` 中 `type in ('app','url')` 的条目 | 保留 name/target/group/note/added/type |
| todo | `todo.json` 全量 | 保留 id/title/done/due/group |

导入策略为**整表替换**：导入前先把该 Tab 在存储中对应的现有项清空，再写入文件内容，确保备份/恢复语义干净。

## 验证

- `node --check` 校验 `static/index.html` 内联 JS：通过。
- `py_compile` 校验 `localhost/modules/*.py`：通过。
- curl 实测 `/api/export?tab=todo`、`/api/export?tab=folder`、`/api/export?tab=launch`：均返回正确 JSON。
- curl 实测 `/api/import?tab=todo`：导入 1 条后 `todo.json` 被替换；恢复备份后数据复原。
- curl 实测 `/api/folder/delete`、`/api/app/delete`、`/api/todo/delete`：均返回 `{"ok":true}`。
- 服务已单实例重启，浏览器刷新即可看到最新 UI。

## 涉及文件

- `localhost/static/index.html`（CSS + ICON + renderNav + exportTab/importTab）

## 已知限制 / 后续可改进

- 导入文件目前不做 schema 校验，若用户选错文件格式会 alert 失败信息。
- 导入为整表替换，会覆盖当前 Tab 全部数据；导入前建议先导出备份（当前按钮顺序已是「导出」在前、「导入」在后，符合先备后导的心智模型）。
