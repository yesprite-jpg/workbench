# 标准答案要点（批改用）

## 题 1

- `core.py` 中 folder 的匹配/删除/更新条件：`e.get("type") in (None, "path")`（兼容老数据无 `type` 字段）。
- `backup.py` 的 `TAB_FILTERS["folder"]`：`lambda e: e.get("type") == "folder"`。
- 因此老数据 folder（无 `type` 字段）在导出时不会被 `folder` tab 导出，在导入时也不会被 `folder` tab 的"清空现有项"清掉；但如果用户手动构造了带 `type: "folder"` 的 JSON 导入，就会引入两套 folder 并存，或导致后续按 `type` 过滤的逻辑不一致。
- 核心：两边对 folder 的识别语义不一致，老数据在导入导出视角下是"不可见"的。

## 题 2

- 最直接原因：前端把这条请求当作 `kind='folder'` 发到了 `/api/folder/add`，后端 `add_entry('folder')` 对 `path` 字段调用 `os.path.isdir()`，而 `.exe` 是文件不是目录。
- 修复方向：
  - 前端：添加入口弹窗应区分"文件夹"/"软件"/"网址"三种类型，或根据路径后缀自动识别，不能把 exe 当 folder 提交。
  - 后端：可以保留严格校验，但错误提示可以更明确（例如"请使用软件入口添加可执行文件"）。
  - 两边都要改更稳妥：前端按正确 kind 发请求，后端在 kind 错配时给出清晰提示。

## 题 3

至少两种可能：
1. **kind / key 不匹配**：前端提交的 `kind` 或 `key`（path/target）与磁盘 entry 不一致。例如前端把无 `type` 的老 folder 当 `folder` 删，但提交的 key 被归一化后与磁盘不一致；或 app/url 的 target 路径大小写/斜杠不一致。
2. **导入导出改写了数据结构**：导入后 entry 的 `type` 字段被改写（例如从 `None` 变成 `"folder"`，或反过来），导致 `delete_entry` 的匹配条件无法满足。
3. （加分项）**重复项/脏数据**：entries.json 里存在重复或畸形项，删除只删了一条，再次删除同名入口时报未找到。

验证方法：
- 打印/日志化前端实际发送的 `kind` + `key`。
- 直接 Read `entries.json` 比对被删项的实际字段。
- 用 curl/Postman 或 Python 脚本直接调后端接口复现。

## 题 4

- `_CFG_LOCK` 解决的是**并发写覆盖**（多个请求同时读-改-写导致丢数据或 WinError 5）。
- 当前报错是**逻辑匹配失败**（找不到入口、类型校验失败），不是并发冲突，也不是文件保存失败。
- 不是同一类问题：T45 是并发安全/原子性问题；当前 bug 是导入导出与旧数据/前端类型选择不一致导致的业务逻辑问题。

## 题 5

至少三种具体操作：
1. **导出 folder tab → 再导入 → 检查老 folder 是否丢失或被错误分类**：验证导入导出对无 `type` 老数据的处理。
2. **添加一个新 folder（真实存在的临时目录）→ 刷新页面 → 再删除**：验证增删链路。
3. **添加一个新 app（指向真实存在的 .exe）→ 刷新页面 → 再删除**：验证 kind=app 的增删链路，且前端不能把 exe 当 folder 发。
4. **编辑一个老 folder 入口**：验证 update_entry 对无 `type` 字段的兼容性。

保护真实数据：
- 验证前复制 `entries.json` 到 `entries.json.backup.<时间戳>`。
- 优先用临时目录/不重要的测试入口做炮灰。
- 验证结束后若数据被污染，从备份还原。
