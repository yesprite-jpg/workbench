# T44 — 按 Tab 导入导出数据（基于 T43 重新实现）

## 状态

- **状态**：✅ 完成（临时副本 6 项断言全过）
- **代码提交**：<提交后补>
- **涉及文件**：
  - `localhost/modules/backup.py`（新建）
  - `localhost/modules/__init__.py`
- **触发原因**：用户反馈自导入导出功能加入后出现"无法删除和添加"的怪问题，要求回滚到 T43 后重新实现。
- **说明**：原 T44（`8da84d0`）因 folder 类型识别与 T43 数据约定冲突而被整体撤销；本分片描述的是回滚后基于 T43 重新实现的版本。

## 根因（被撤销的旧 T44）

旧 `backup.py` 对 folder 条目的识别与 `core.py` 不一致：

- `core.py` / `folder_entry.py` 约定：folder 条目**无 `type` 字段**（或兼容老数据 `type='path'`）。
- 旧 `backup.py` 却用 `type == 'folder'` 过滤 folder。

后果：

1. **导出 folder 为空**：所有真实 folder 都没有 `type`，`TAB_FILTERS['folder']` 一个都匹配不上，导出得到空数组。
2. **导入 folder 语义异常**：虽然空 items 不会清空现有 folder，但用户一旦手动或工具把 folder 改成 `type='folder'`，再导入 folder 就会把老 folder 全部删除。
3. **数据撕裂感**：folder 与 launch 的导入/导出边界不贴合真实存储约定，用户感知为"导入导出后增删异常"。

## 修复（新 T44）

基于 T43 数据约定重写 `backup.py`：

1. folder 判定统一为 `_is_folder(e)`: `type is None or type == 'path'`，与 `core.py` / `folder_entry.py` 一致。
2. launch 判定保持 `_is_launch(e)`: `type in ('app', 'url')`。
3. 导出前 `_normalize_entry` 清洗：去掉运行时字段（如 `count`、`link`），只保留可持久化字段。
4. 导入策略仍为整表替换，但基于正确的过滤条件，folder/launch 互不干扰。
5. `__init__.py` 将 backup 注册为路由模块（非 Tab 模块，只贡献 `/api/export`、`/api/import`）。

## 验证

在临时副本上跑 6 项断言（非破坏性，真实 `entries.json` 未碰）：

1. ✅ 导出 folder 数量 = 8（全部老 folder，无 type）。
2. ✅ 导出 launch 含 app=2、url=3。
3. ✅ folder 导入往返后 folder 数量仍为 8。
4. ✅ launch 导入往返后 app=2、url=3。
5. ✅ 往返后删除 maya（app）成功。
6. ✅ 删除后重新添加 maya 成功。

## 回滚说明

- 代码已通过 `git reset --hard 272e389` 回滚到 T43。
- `entries.json` / `todo.json` 运行数据已单独备份并恢复，未随代码回滚丢失。
- 旧 T44/T45/T46 的提交不再在 `HEAD` 历史中；新 T44 是基于 T43 重新实现的干净提交。

## 后续待用户操作

- 重启 `localhost:8765` 服务（Python 不热重载），新 `backup.py` 与 T43 代码才生效。
- 如需恢复 T45 的并发读写锁修复，可单独再起一个 task 评估合并。
