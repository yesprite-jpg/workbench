# 新 agent 答卷

> 答题时间：2026-08-17 11:33
> 答者：新会话接手 agent（billy-handoff init）
> 说明：以下为基于 HANDOFF.md + 已读源码（core.py / backup.py / __init__.py / folder_entry.py / app_launch.py / url_entry.py / entries.json / index.html 片段）的理解作答，未读取 ANSWERS.md。

---

## 题 1 — 导入导出为何"漏掉/错分" folder 入口

根因是**两套代码对"什么是 folder 入口"的定义不一致**：

- `core.py` 的增删改（尤其 `delete_entry` / `update_entry` / `folder_entry._path_entries`）把 folder 定义为 `e.get("type") in (None, "path")` —— 即**没有 `type` 字段**、或 `type == "path"` 的都算 folder。这是为兼容"老数据"（只有 `{name, path, group}`、无 `type`）而留的宽松口径。
- `backup.py` 的 `TAB_FILTERS["folder"]` 却是 `lambda e: e.get("type") == "folder"` —— 要求 `type` **严格等于** `"folder"`。

后果：当前 `entries.json` 前 7 条 folder 是老数据、根本没有 `type` 字段（如"待办 raw/todo""媒体库 mediaTemp"等）。
- **导出（漏掉）**：`handle_export` 按 `TAB_FILTERS["folder"]` 过滤，这 7 条 `e.get("type")` 为 `None`，`None == "folder"` 为 `False`，于是它们**不会被打包进 folder 标签的导出 JSON**——备份文件里压根没有这些 folder，用户以为导出了全部文件夹，其实缺了一大半。
- **导入（错分）**：`handle_import` 做"整表替换"，逻辑是 `kept = [e for e in entries if not filt(e)]` 再 `cfg["entries"] = kept + items`。因为 legacy folder 的 `type` 是 `None`，`not (None=="folder")` 为 `True`，它们被算进"kept"而保留；但被导入的 `items` 本身是按"严格 folder"语义筛选/导出出来的子集，整个 restore 链路的"folder 集合"语义被两套口径撕裂——导出的不全、导入时又只能靠 `None` 这个巧合值兜底保留。一旦前端把导入回来的文件当唯一真源、或有人手动把老 folder 补成 `type:"path"`/其它值，legacy folder 就会被真正错分或丢失。

一句话：**core.py 认"无 type = folder"，backup.py 只认"type=='folder'"**，两边对 folder 的身份判定各说各话，导致老数据在导出时被静默漏掉、在导入语义上错位。

---

## 题 2 — maya 添加报"该文件夹不存在或不是目录"的直接原因与修复方向

**直接原因（路由/参数层）**：报错文案 `"该文件夹不存在或不是目录"` 只可能来自 `core.add_entry('folder', data)` 里的 `if not os.path.isdir(abspath): return (False, "该文件夹不存在或不是目录")`。而 `add_entry("folder", …)` 只会被 `/api/folder/add`（`folder_entry.handle_add`）调到。也就是说：**前端把这次添加请求以 kind=folder 发到了 `/api/folder/add`，而提交的路径是 `D:\Program Files\Autodesk\Maya2022\bin\maya.exe`（一个文件），后端 `os.path.isdir()` 对文件返回 False，于是报这个错。**

证据链：HANDOFF 记录用户截图里表单标题是"添加入口"、字段是"文件夹路径"——这正是 `index.html` 里 `type==='folder'` 时的文案（`edit-title`："添加入口"、field2-label："文件夹路径"）。maya 本应是"启动"标签下的 `type:"app"`（它现在确实已以 `type:"app"` 存在于 entries.json）。所以是**添加软件时用了 folder 表单/路由**。

**修复方向**：
- 主因大概率是**前端**：需确认"启动"标签的添加按钮（`#launch-add`）打开的表单在提交时有没有把 `type` 设成 `'app'` 并 POST 到 `/api/app/add`。若它误把 `type` 设成 `'folder'` 或误调了 folder 端点，改前端即可（让软件走 `/api/app/add`、字段标"启动路径（exe/lnk）"）。
- 后端可顺带**硬化报错信息**：当 `kind='folder'` 但路径是已存在的文件时，明确提示"这是文件、请到『启动』标签添加软件"，而不是笼统的"文件夹不存在或不是目录"，减少歧义。后端 `isdir` 本身是对的（folder 必须是目录），**不必为兼容文件而放宽**。
- 结论：**前端为主、后端为辅，两边都要动一点**（前端路由/type 修正 + 后端更清晰的错误文案）；后端核心校验逻辑不变。动手前须先读 `index.html` 的 `edit-title`/submit 段（851/853/889/909 行附近），确认 launch-add 表单实际提交到哪个端点、带什么 type，再下结论。

---

## 题 3 — 磁盘上明明有 entry，却提示"未找到该入口"的两种可能及验证

`delete_entry` 在 `len(kept) == len(entries)`（即没有任何 entry 命中 `kind+key`）时返回该提示。磁盘上有 entry 却报"未找到"，至少两种可能：

1. **kind 与 key 不匹配（前端发错）**：前端删除时提交的 `kind` 与磁盘上该 entry 的 `type` 对不上。例如该 entry 实际是 `type:"app"`，但前端以 `kind='folder'` 提交了删除；`delete_entry('folder', key)` 只匹配 `e.get("type") in (None, "path")`，`app` 不在其中 → 不命中 → 报未找到。这往往和导入导出把 `type` 字段改写/丢失、导致前端按旧 tab 渲染后发错 kind 有关。
   - **验证**：开浏览器 Network，看实际 `POST /api/.../delete` 的 body（kind + key），与 `entries.json` 里该 entry 的 `type`、`path`/`target` 逐字比对；再用 `curl` 以同样的 kind+key 复现。

2. **导入导出改写了 entries.json，使 key 失效 / entry 被去 type**：因为题 1 的两套 `type` 口径不一致，一次"导出 folder → 导入还原"可能让 legacy folder 丢失 `type` 或被重排；或导入"整表替换"后 entries 数组里出现**重复/路径大小写或引号差异**的条目。前端列表是从**导入前**的缓存渲染的，拿着旧的 key 去删一个已经不存在于当前磁盘结构里的 key → 不命中。
   - **验证**：直接 `Read` 当前 `entries.json`，定位目标 entry，检查其 `type` 字段和 `path`/`target`；再用 `curl GET /api/folder/list`（或 launch/list）拿到后端真实返回的 key，拿这个真实 key 去 `POST /api/.../delete` 复现，确认是"前端旧缓存 key"还是"真删不掉"。
   - 附：第三种较常见的是**前端列表已陈旧**（导入后没重新拉列表），拿着过期 key 删除。验证：导入/改动后强制刷新列表再删。

---

## 题 4 — T45 的 `_CFG_LOCK` 为何解释不了这两类新报错；是否同类

**解释不了**。两者是不同性质的问题：

- T45（`_CFG_LOCK` 可重入锁）修的是**并发原子性 / 竞态**：原本 `load_cfg → 修改 → save_cfg` 不在同一把锁内，并发请求会互相覆盖，导致 WinError 5、入口被覆盖/丢失/重复。它是**"同一时刻多请求抢写"**导致的偶发数据损坏。
- 当前两类报错（"找不到入口""类型校验不通过"）是**单请求内确定性发生的语义/模式不一致**：
  - 根本上是 `type` 字段口径在 `core.py` 与 `backup.py` 之间不一致 + 前端把文件当 folder 提交；
  - 不依赖并发，一个人慢慢点也会稳定复现；
  - 即便 `_CFG_LOCK` 把保存做成了原子，它**既不会让"以 folder 类型添加 .exe 文件"通过 `isdir` 校验，也不会让 backup 的 `== 'folder'` 过滤器认出无 type 的 legacy folder**。锁只保证"写不打架"，不修正"逻辑判错"。

结论：**不是同一类问题**。T45 是并发/原子性；当前是**数据 schema/类型谓词一致性 + 前端路由**。锁是必要基础设施，但对此 bug 无能为力，不能拿它当"已修好"的依据。

---

## 题 5 — 定位修复后如何验证"真的修好" + 如何保护真实数据

**保护真实数据（先备后测）**：
- 动任何增删/导入导出前，先把 `entries.json`、`todo.json` 复制到非 git 跟踪的临时目录（如 `F:\workbench\localhost\_verify_bak\YYYYMMDD-HHMM\`）作为炮灰备份；验证出错直接拷回还原。严禁拿真实运行数据直接试。
- 牢记 `entries.json`/`todo.json` 是运行数据，**永不 `git add`**；提交只含代码/文档（`core.py`/`backup.py`/`static/index.html`/`docs/STATUS.md`/`changelog/...`）。

**至少三种贴近真实的验证操作**：
1. **UI 全链路（在备份副本上）**：用备份好的 `entries.json` 起一份临时副本，浏览器真实点：在"启动"标签添加 maya（`.exe`）→ 不报错；删除某卡片 → 不报"未找到"；文件夹标签导出 → 导入还原 → 卡数一致、无重复。对照用户原报的两类症状全部消失。
2. **API 级回归（curl）**：服务跑起来后，
   - `curl -X POST localhost:8765/api/app/add -d '{"name":"maya","target":"D:/Program Files/Autodesk/Maya2022/bin/maya.exe","type":"app","group":"工具"}'` → 期望 `{"ok":true}`，不再出现"文件夹不存在或不是目录"；
   - `curl localhost:8765/api/export?tab=folder` → 确认**前 7 条 legacy（无 type）folder 也出现在 items 里**（修复前会被漏掉）；
   - 把导出的 folder + launch 再 `POST /api/import` 回去 → 对比导入前后 `entries` 数量与内容，无丢失、无重复、无 type 错分。
3. **断言 legacy folder 在导入导出往返中守恒**：导出 folder → 记录 items 数（应 = 全部 folder，含无 type 的老条目）→ 清空再导入 → 再导出，数量/路径与原先完全一致；用 `diff` 或脚本比对导入前后 `entries.json` 中 folder 子集。
4. （补充）**删除幂等**：对同一 entry 连续删除两次，第二次应稳定报"未找到"而非崩溃；批量删除 `keys:[]` 边界正确。

做完以上，再在 `docs/STATUS.md` 记一progress、在 `changelog/2026-08-17.md` 补一条"改了哪些"，commit 仅代码与文档。
