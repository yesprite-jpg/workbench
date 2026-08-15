# T16 - 抽屉子项 path 字段修复

## 任务
修复抽屉内点击文件夹无法进入子目录的问题（T15 的后续补锅）。

## 根因
T15 已实现前端抽屉导航逻辑：文件夹行点击时调用 `drawerRender(f.path, f.name)`。但 `core.scan_entry` 返回的子项字典里**没有 `path` 字段**，前端拿到的 `f.path` 是 `undefined`，于是 `/api/folder/drawer?path=undefined` 请求失败，抽屉内容不刷新，用户感知就是"点不进去"。

## 改动
- `localhost/modules/core.py`：
  - `scan_entry` 给每个 child 增加 `"path": p`（绝对路径）。
  - 顺手修复 `make_link` 中 file:// 链接的空格编码 bug：原先 `os.path.abspath(...).replace(" ", "%20") and "file:///" + ...` 的 `%20` 替换被 `and` 短路丢弃，改为统一返回 `"file:///" + os.path.abspath(...).replace("\\", "/").replace(" ", "%20")`。

## 验证
1. 直接调用 `core.scan_entry(...)` 确认子项含 `path` 字段。
2. 杀掉所有占用 8765 端口的旧 serve.py 进程后，启动干净服务，访问 `/api/folder/drawer?path=F:/obsidianTemp/maopao/raw`：
   - 子项均含 `path`；
   - 取 `mediaTemp` 的 `path` 再次请求 `/api/folder/drawer?path=<mediaTemp_path>`，成功返回子目录内容。

## 为何之前 T15 没测出来
T15 用 curl 只验证了 `is_dir` 字段存在且正确，**没有验证点击后二次请求的 `path` 参数是否有效**。抽屉交互的真实链路（点击 → 取 path → 二次请求）在 T15 没有闭环测试，导致缺字段问题漏到用户侧。

## 教训
- 数据契约不是"字段存在"就够了，mutation/导航类功能必须做端到端的二次请求验证。
- 端口被多个旧 serve.py 占用也是干扰因素：`pkill -f serve.py` 在 Windows 下没杀干净，测试一直打到旧代码，掩盖了新代码的真实效果。

## 关联
- 前置：T15 抽屉文件夹就地导航（前端逻辑正确，但后端缺 `path` 字段）。
- 后续：待用户本机重启服务后浏览器实测确认。
