# HANDOFF — 导入导出后卡片增删异常

> 给下个 agent 的开场白：
> **我是 workbench 本地服务（localhost:8765）的当前维护者。当前会话上下文已满，需要新开对话继续处理 bug。请立即调用 `billy-handoff init` 读档并答题，不要直接开始修代码。**

## 当前在干什么

用户报告：自从加了「导入/导出数据」功能后，首页卡片出现两类异常：
1. **无法删除**：点卡片删除后弹窗提示「删除失败：未找到该入口（可能已被删除）」。
2. **无法添加**：在「添加入口」弹窗里填 maya（路径 `D:\Program Files\Autodesk\Maya2022\bin\maya.exe`），提示「添加失败：该文件夹不存在或不是目录」。

用户要求上下文满了要开新对话处理，并指定用 `billy-handoff` 交接。

## 刚做完什么 / 正卡在哪 / 下一步该干什么

- **上一轮（本会话 earlier）刚修过 T45**：`core.py` 里把 `load_cfg`→修改→`save_cfg` 整段包进 `_CFG_LOCK` 可重入锁，解决了并发保存导致的 WinError 5 和入口被覆盖问题。相关提交是 `d041ac4`（根治）+ `5e13855`（文档）。
- **但用户现在报告的是另一类症状**：不是保存报错，而是「找不到入口」和「类型校验不通过」。症状出现在导入导出功能上线之后。
- **下一步该干什么**：新 agent 需要**先复现/定位**，判断是 `backup.py` 导入导出破坏了 entries.json 的 `type` 字段一致性，还是前端在添加/删除时传错了 `kind`，或者是老数据（没有 `type` 字段的 folder 入口）与新逻辑不兼容。定位后再修复，修复后必须跑真实增删验证（参考 T45 的 verification-before-completion 纪律）。

## 领会精髓的关键点

1. **entries.json 有两种 folder 入口形态**：
   - 老数据只有 `{name, path, group}`，没有 `type` 字段。
   - 新数据/导入导出期望 folder 有 `type: "folder"`。
   - `core.py` 的 `delete_entry` / `update_entry` 对 folder 的匹配条件是 `e.get("type") in (None, "path")`；`backup.py` 的导入导出却按 `type == "folder"` 过滤。两边语义不一致，**老数据在导入导出时会被漏掉或错误分类**。

2. **添加失败"该文件夹不存在或不是目录"不等于文件系统真不存在**：
   - 用户填的是 `.exe` 文件路径，但前端可能把请求发到了 `/api/folder/add`（kind=folder），后端 `add_entry('folder')` 会调 `os.path.isdir()`，文件路径自然失败。
   - 也有可能是 `entries.json` 里已有同 path 的 folder 入口（或重复项），导致匹配失败。

3. **删除失败"未找到该入口"要分两层查**：
   - 前端提交的 `kind` + `key`（path/target）是否与磁盘上的 entry 一致。
   - 磁盘上的 entry 是否已经被导入导出逻辑改写/删除/去掉了 `type` 字段。

4. **Workbench 有严格的"声称完成前必须当场实跑验证"纪律**（来自 T45 / superpower verification-before-completion）：
   - 不要只读代码就下结论。
   - 必须实际调接口或实际点 UI，确认添加/删除/导入/导出全链路通过。
   - 验证前备份 `entries.json` / `todo.json`，用临时目录做炮灰，非破坏性验证。

5. **运行数据不进 git**：
   - `entries.json`、`todo.json` 是运行数据，永远不要 `git add`。
   - 提交只包括代码/文档：`core.py`、`todo.py`、`backup.py`、前端 `static/index.html`、`docs/STATUS.md`、`changelog/YYYY-MM-DD.md`。

## 该读哪些文件补脑

- `F:\workbench\localhost\modules\core.py`：增删改查核心，重点看 `add_entry` / `delete_entry` / `update_entry` / `delete_entries` / `_CFG_LOCK`。
- `F:\workbench\localhost\modules\backup.py`：导入导出实现，重点看 `TAB_FILTERS` 和 `handle_import`。
- `F:\workbench\localhost\modules\__init__.py`：路由注册，看 `/api/folder/add|update|delete` 等映射到哪些函数。
- `F:\workbench\localhost\static\index.html`：前端单文件，内联 JS，重点搜 `api/folder`、`api/app`、`api/url`、导入导出按钮相关代码。
- `F:\workbench\localhost\entries.json`：当前真实运行数据（只读，修改前先备份）。
- `F:\workbench\docs\STATUS.md`：项目台账，更新进度用。
- `F:\workbench\changelog\2026-08-17.md`：当天变更记录，修复后补一条。
- `F:\workbench\.workbuddy\memory\MEMORY.md` + `2026-08-17.md`：项目级记忆/用户偏好（UI 暗色极简风格、运行数据铁律等）。
- `C:\Users\Dell\.workbuddy\plugins\cache\codebuddy-plugins-official\superpowers\4.0.3\skills\verification-before-completion\SKILL.md`：如果要用 verification 纪律，先读它。

## 已观察到的关键现象（供新 agent 参考）

- 当前 `entries.json` 有 13 条 entries：前 7 条是"老数据"folder（无 `type` 字段），后 6 条是 app/url（有 `type` 字段），其中 maya 已是 `type: "app"`。
- 用户截图里添加 maya 失败时，前端表单标题是"添加入口"，字段是"文件夹路径"，说明请求很可能按 folder 类型提交，但路径是文件。
- 用户截图里删除失败的页面路径看起来是 `/raw/todo` 视图，但显示了多个卡片——需确认前端是否把 entries 全量渲染，或分组/路由逻辑出错。
