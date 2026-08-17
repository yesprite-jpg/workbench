# T47: 前端右键单条删除 key 前缀 bug 修复

## 问题
用户反馈回滚到 T43 后，卡片仍然"无法添加和删除"。截图显示删除弹窗：

> 删除失败：未找到该入口（可能已被删除）

## 根因
`localhost/static/index.html:676` 在构造右键菜单删除项时，错误地把 `selId(type, keyOf(type, item))` 当成裸 key 传给了 `delOne`。

- `selId(type, key)` 会生成 `"folder::C:\\path"` 这种带 `type::` 前缀的字符串（用于 `selected` 集合去重）
- `delOne` 直接将该字符串作为 `{path:key}` / `{target:key}` 发往 `/api/{type}/delete`
- 后端 `core.delete_entry` 用 `os.path.normpath(_strip_quotes(key).replace("/","\\"))` 归一匹配，不会理解 `folder::` 前缀
- 因此请求 key 与 `entries.json` 中裸存的 `path`/`target` 永远不相等，返回"未找到该入口"

**批量删除一直正常**，因为 `batchDelete` 先用 `splitId(id)` 把 `type::key` 拆回裸 key 再发送。

## 修复
文件：`F:\workbench\localhost\static\index.html`

```javascript
// 修改前（约 676 行）
const key = selId(type, keyOf(type, item));

// 修改后
const key = keyOf(type, item);
```

此改动同时让 `delOne` 内的收藏清理 `FAV.filter(f=>!(f.type===type && f.key===key))` 与选择集清理 `selected.delete(selId(type,key))` 恢复一致。

## 验证
- 离线直接调用 `core.delete_entry('folder', 'F:\\workbench')`：成功，只删目标，无其他数据丢失
- 离线直接调用 `core.delete_entry('app', r'D:\Program Files\Autodesk\Maya2022\bin\maya.exe')`：成功
- 启动 `localhost:8765` 服务后 curl 验证：
  - `POST /api/folder/delete {"path":"F:\\workbench"}` → `{"ok":true}`
  - `POST /api/app/delete {"target":"D:\\Program Files\\Autodesk\\Maya2022\\bin\\maya.exe"}` → `{"ok":true}`
- 验证后从备份恢复 `entries.json`，仅保留对脏 `type:"folder"` 字段的清理

## 脏数据清理
旧 T46 进程曾在 `entries.json` 中写入一条脏数据：

```json
{ "name": "工作台", "path": "F:\\workbench", "group": "常用", "type": "folder" }
```

T43 约定 folder 不写 `type`，该脏条目会导致 folder Tab 不显示且无法重加。本次仅删除该条目的 `"type": "folder"` 字段，保留 name/path/group。该改动属于运行数据，不进 git。

## 服务重启
修复前 8765 端口无 Python 进程；修复后已重新启动服务（后台 task_id: kHxye1）。浏览器刷新 localhost:8765 即可加载最新 `index.html`。

## 涉及文件
- `F:\workbench\localhost\static\index.html`（唯一代码改动）
- `F:\workbench\localhost\entries.json`（仅运行数据清理，不进 git）
