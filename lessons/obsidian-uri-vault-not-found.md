---
title: Obsidian URI 报 "Vault not found" 的两次踩坑与硬规则
type: note
tags: [obsidian, uri, 调试, folder-launcher]
created: 2026-08-14
source: "https://help.obsidian.md/Advanced+topics/Using+obsidian+URI"
---

# Obsidian URI 报 "Vault not found" 的两次踩坑与硬规则

> 背景：folder-launcher 工作台用 `obsidian://` 链接从浏览器 HTML 直达 Obsidian 笔记。
> 点链接时 Obsidian 弹 "Vault not found"（找不到库）。排查后发现**两个独立坑**，修一个还剩一个。

---

## 一、现象

点击 `launcher.html` 里库内文件的链接，Obsidian 弹出报错：

```
Vault not found
Could not find a vault with the name ...
```

链接形如 `obsidian://open?vault=...&...`。

---

## 二、根因（两次修复）

### 坑 1：vault 参数用了「文件夹名」而不是「内部 ID」

第一次链接：`obsidian://open?vault=maopao&file=...` → 报错。

- Obsidian 的 `vault` 参数**接受名称或内部 ID**，但实测**名称经常不认**，必须用注册表里的 16 位 hash ID。
- ID 来源：`%APPDATA%\obsidian\obsidian.json` 的 `vaults` 字典 **key**（不是 value 里的 name 字段）。
- 本机 maopao 库的 ID：`591434a8850cbbb0`（对应 `path: F:\obsidianTemp\maopao`）。

**修复**：生成器加 `find_vault_id()`，启动时按 `vault_root` 反查 ID 写进链接。

### 坑 2：用 `path=` 传了「相对路径」

改 ID 后仍报错。链接：`obsidian://open?vault=591434a8850cbbb0&path=raw/inbox/...`

- 官方文档规定：**`path=` 必须是绝对文件路径**，且会**忽略** `vault` 和 `file`。
- 我传的是 `raw/inbox/...`（vault 内相对路径），Obsidian 拿它当绝对路径去文件系统找，找不到匹配 vault → 报 "Vault not found"。
- 即使 `vault=` 已经写对，`path=` 也会因为优先级最高而把它**忽略掉**，所以报错依旧。

**修复**：库内文件改用 `file=` 传 **vault 内相对路径**，并遵守下面三条硬规则。

---

## 三、Obsidian URI 三条硬规则（必背）

| 参数 | 含义 | 关键约束 |
|------|------|---------|
| `vault=` | 库标识 | 名称**或**内部 ID（**ID 最稳**，从 `obsidian.json` 取） |
| `file=` | vault 内相对路径 | **md 文件省略 `.md` 后缀** |
| `path=` | **绝对**文件路径 | 会**忽略** `vault`/`file`；错用相对路径就报 Vault not found |
| — | `/` 编码 | 路径里的 `/` 应编码为 `%2F`（Python `urllib.parse.quote(rel, safe='')`） |

附：简写格式也可用，无需 `?action`：
- `obsidian://vault/<name>/<file>`
- `obsidian:///absolute/path/to/note`

---

## 四、正确链接示例

解码前：
```
obsidian://open?vault=591434a8850cbbb0&file=raw%2Ftodo%2F%E5%B8%B8%E7%94%A8%E5%A4%87%E5%BF%98%E5%BD%95
```
解码后（即官方文档示例等价形式）：
```
obsidian://open?vault=591434a8850cbbb0&file=raw/todo/常用备忘录
```

---

## 五、生成器里的修复位置

文件：`F:\workbench\backup_file_version\generate_launcher.py`（file:// 版备份，已迁出 vault，现属 workbench 独立项目）

- `find_vault_id(vault_root)`：读 `%APPDATA%/obsidian/obsidian.json`，按 `path` 反查 ID。
- `make_link(abspath, vault_root, vault_id)`：
  - 库内**文件** → `obsidian://open?vault=<ID>&file=<rel>`（rel 去 `.md`、`/`→`%2F`）
  - 库内**文件夹** → 扫最近修改的 md 作落点，同样走 `file=`
  - 库外 / 兜底 → `file://` 绝对路径（打开资源管理器）

---

## 六、验证方法（重跑生成器后）

```bash
# 产物里应：vault=ID / file= / 不含 .md / 含 %2F，且 path= 出现 0 次
grep -o 'obsidian://open[^"]*' launcher.html | head
```

本机实测：36 条 `obsidian://` 链接全部满足 `vault=591434a8850cbbb0` / `file=` / 去 `.md` / `%2F` 编码，`path=` 0 次。

---

## 七、教训

涉及任何 `obsidian://` 链接生成，**先查官方文档 + 对照示例**，不要凭记忆拍脑袋。
URI 这块有 4 个易混点（vault 名称 vs ID、`file=` vs `path=`、`.md` 省略、`/` 编码），一次只记一条不够——容易漏掉其余。
