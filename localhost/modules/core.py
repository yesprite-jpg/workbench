# -*- coding: utf-8 -*-
"""共享工具：被 server 与各模块共同引用，避免循环依赖。

位置：localhost/modules/core.py
- 配置读写（entries.json / todo.json）
- Obsidian URI 路由（make_link / find_vault_id）
- 目录扫描（scan_entry）
- 白名单判定（is_under_any）+ 进程内临时白名单 ALLOWED_EXTRA
- 前端视图加载（load_index_html）
所有"URI 坑"集中在此，改打开逻辑只动这里。
"""
import json
import os
import re
import urllib.parse
import datetime

HERE = os.path.dirname(os.path.abspath(__file__))          # localhost/modules
PROJECT_ROOT = os.path.dirname(HERE)                        # localhost
DATA_DIR = os.environ.get("WB_DATA_DIR") or PROJECT_ROOT    # 运行数据目录（worktree 隔离用 WB_DATA_DIR 覆盖，默认 localhost）
ENTRIES_PATH = os.path.join(DATA_DIR, "entries.json")
TODO_PATH = os.path.join(DATA_DIR, "todo.json")
STATIC_HTML = os.path.join(PROJECT_ROOT, "static", "index.html")

# 运行数据目录兜底：WB_DATA_DIR 可能指向尚未创建的隔离目录（如 decouple_data/），
# 模块导入即确保目录存在，避免 save_cfg/load_cfg/todo/notes 写文件时抛 [Errno 2] No such file or directory。
os.makedirs(DATA_DIR, exist_ok=True)
PORT = int(os.environ.get("WB_PORT") or "8765")             # worktree 隔离用 WB_PORT 覆盖（默认 8765，主服务无副作用）
MAX_CHILDREN = 60
MD_SCAN_DEPTH = 3

# 进程内临时允许集：临时入口经 /api/allow 注册，不落盘、不污染 entries.json
ALLOWED_EXTRA = set()


def _strip_quotes(s):
    """剥离用户粘贴路径时带入的首尾单/双引号（如 "D:\\foo\\bar.exe"）。"""
    s = (s or "").strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in ('"', "'"):
        s = s[1:-1].strip()
    return s


def find_vault_id(vault_root):
    """在 Obsidian 注册表按路径反查 vault 内部 ID（实测名称不认）。找不到回退 None。"""
    appdata = os.environ.get("APPDATA") or os.path.expanduser("~/AppData/Roaming")
    cfg_path = os.path.join(appdata, "obsidian", "obsidian.json")
    if not os.path.isfile(cfg_path):
        return None
    try:
        with open(cfg_path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError):
        return None
    vr_norm = vault_root.replace("\\", "/").rstrip("/").lower()
    for vid, info in (data.get("vaults") or {}).items():
        p = (info.get("path") or "").replace("\\", "/").rstrip("/").lower()
        if p == vr_norm:
            return vid
    return None


def make_link(abspath, vault_root, vault_id):
    """智能打开：
    - 库内 .md 文件 -> obsidian://（跳 Obsidian 打开具体笔记）
    - 库内文件夹 / 库外任意 -> file://（前端 JS 转 path 调 /api/open，弹资源管理器）
    """
    ar = abspath.replace("\\", "/").lower().rstrip("/")
    vr = vault_root.replace("\\", "/").lower().rstrip("/")
    if ar == vr or ar.startswith(vr + "/"):
        if os.path.isfile(abspath) and abspath.lower().endswith(".md"):
            rel = abspath[len(vault_root):].lstrip("\\/").replace("\\", "/")
            rel = rel[:-3]  # 去 .md
            return "obsidian://open?vault=%s&file=%s" % (
                urllib.parse.quote(vault_id, safe=""),
                urllib.parse.quote(rel, safe=""),
            )
    return "file:///" + os.path.abspath(abspath).replace("\\", "/").replace(" ", "%20")


def load_cfg():
    try:
        with open(ENTRIES_PATH, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        # 文件不存在/损坏：返回默认空配置，而非让服务崩溃（首启隔离目录时常见）
        return {"entries": []}


def save_cfg(cfg):
    """原子写回 entries.json（先写临时文件再 replace，避免半截写入）。"""
    os.makedirs(DATA_DIR, exist_ok=True)  # 双保险：防止运行期目录被删
    tmp = ENTRIES_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
    os.replace(tmp, ENTRIES_PATH)


def add_entry(kind, data):
    """往 entries.json 追加一个新入口。返回 (ok, error)。

    kind: 'folder' | 'app' | 'url'
    data: dict{name, path(文件夹) / target(软件·网址), group(可选)}
    校验点：
    - 名称必填；不允许与已有同类型入口重复（按 path/target 归一后比较）
    - folder：路径须真实存在且是目录
    - app   ：target 须是本地存在的文件（v1 不支持命令/脚本）
    - url   ：target 须以 http(s):// 开头
    """
    if kind not in ("folder", "app", "url"):
        return (False, "未知类型")
    if not isinstance(data, dict):
        return (False, "参数格式错误")
    name = (data.get("name") or "").strip()
    if not name:
        return (False, "名称必填")
    cfg = load_cfg()
    entries = cfg.setdefault("entries", [])
    if kind == "folder":
        raw = _strip_quotes(data.get("path"))
        if not raw:
            return (False, "文件夹路径必填")
        abspath = os.path.abspath(raw.replace("/", "\\"))
        if not os.path.isdir(abspath):
            return (False, "该文件夹不存在或不是目录")
        for e in entries:
            if e.get("path") and os.path.normpath(e["path"]) == os.path.normpath(abspath):
                return (False, "该文件夹已在入口中")
        entries.append({"name": name, "path": abspath, "group": (data.get("group") or "").strip()})
    else:  # app / url
        raw = _strip_quotes(data.get("target"))
        if not raw:
            return (False, "目标必填")
        if kind == "url":
            if not re.match(r"^https?://", raw, re.IGNORECASE):
                return (False, "网址须以 http:// 或 https:// 开头")
        else:  # app
            ap = os.path.abspath(raw.replace("/", "\\"))
            if not os.path.isfile(ap):
                return (False, "该软件路径不存在（v1 仅支持本地文件）")
            raw = ap
        for e in entries:
            if e.get("type") == kind and e.get("target") and os.path.normpath(e["target"]) == os.path.normpath(raw):
                return (False, "该%s已在入口中" % ("软件" if kind == "app" else "网址"))
        # added：新增时间由后端自动生成（前端不需填），已传则尊重传入值
        added = (data.get("added") or "").strip() or datetime.date.today().strftime("%Y-%m-%d")
        entries.append({"name": name, "target": raw, "group": (data.get("group") or "").strip(),
                        "note": (data.get("note") or "").strip(), "added": added,
                        "type": kind})
    save_cfg(cfg)
    return (True, None)


def delete_entry(kind, key):
    """从 entries.json 删除一个入口（按 path/target 归一匹配）。返回 (ok, error)。"""
    if kind not in ("folder", "app", "url"):
        return (False, "未知类型")
    if not isinstance(key, str) or not _strip_quotes(key):
        return (False, "key 必填")
    cfg = load_cfg()
    entries = cfg.get("entries", [])
    nk = os.path.normpath(_strip_quotes(key).replace("/", "\\"))
    if kind == "folder":
        kept = [e for e in entries if not (
            e.get("type") in (None, "path") and os.path.normpath(e.get("path", "").replace("/", "\\")) == nk
        )]
    else:
        kept = [e for e in entries if not (
            e.get("type") == kind and os.path.normpath(e.get("target", "").replace("/", "\\")) == nk
        )]
    if len(kept) == len(entries):
        return (False, "未找到该入口（可能已被删除）")
    cfg["entries"] = kept
    save_cfg(cfg)
    return (True, None)


def update_entry(kind, old_key, data):
    """编辑一个入口：按原键(old_key=path/target)定位，整体改写 name + path/target + group。

    校验点（与 add_entry 同源，但排除自身避免误判重复）：
    - 名称必填；folder 路径须真实存在且是目录；app 须本地文件；url 须 http(s)
    - 不允许与同类型其它入口重复（按归一后 path/target 比较，跳过自身索引）
    返回 (ok, error)。
    """
    if kind not in ("folder", "app", "url"):
        return (False, "未知类型")
    if not isinstance(data, dict):
        return (False, "参数格式错误")
    cfg = load_cfg()
    entries = cfg.get("entries", [])
    ok = os.path.normpath(_strip_quotes(old_key).replace("/", "\\"))
    if kind == "folder":
        idx = next((i for i, e in enumerate(entries)
                    if e.get("type") in (None, "path")
                    and os.path.normpath(e.get("path", "").replace("/", "\\")) == ok), None)
    else:
        idx = next((i for i, e in enumerate(entries)
                    if e.get("type") == kind
                    and os.path.normpath(e.get("target", "").replace("/", "\\")) == ok), None)
    if idx is None:
        return (False, "未找到该入口（可能已被删除）")
    name = (data.get("name") or "").strip()
    if not name:
        return (False, "名称必填")
    if kind == "folder":
        raw = _strip_quotes(data.get("path"))
        if not raw:
            return (False, "文件夹路径必填")
        abspath = os.path.abspath(raw.replace("/", "\\"))
        if not os.path.isdir(abspath):
            return (False, "该文件夹不存在或不是目录")
        for i, e in enumerate(entries):
            if i == idx:
                continue
            if e.get("path") and os.path.normpath(e["path"]) == os.path.normpath(abspath):
                return (False, "该文件夹已在入口中")
        entries[idx] = {"name": name, "path": abspath, "group": (data.get("group") or "").strip()}
    else:
        raw = _strip_quotes(data.get("target"))
        if not raw:
            return (False, "目标必填")
        if kind == "url":
            if not re.match(r"^https?://", raw, re.IGNORECASE):
                return (False, "网址须以 http:// 或 https:// 开头")
        else:
            ap = os.path.abspath(raw.replace("/", "\\"))
            if not os.path.isfile(ap):
                return (False, "该软件路径不存在（v1 仅支持本地文件）")
            raw = ap
        for i, e in enumerate(entries):
            if i == idx:
                continue
            if e.get("type") == kind and e.get("target") and os.path.normpath(e["target"]) == os.path.normpath(raw):
                return (False, "该%s已在入口中" % ("软件" if kind == "app" else "网址"))
        old = entries[idx]
        entries[idx] = {"name": name, "target": raw, "group": (data.get("group") or "").strip(),
                       "note": (data["note"] if "note" in data else old.get("note", "")).strip(),
                       "added": (data["added"] if "added" in data else old.get("added", "")).strip(),
                       "type": kind}
    save_cfg(cfg)
    return (True, None)


def delete_entries(kind, keys):
    """批量删除：按 path/target 归一匹配多个键。返回 (removed_count, error)。"""
    if kind not in ("folder", "app", "url"):
        return (0, "未知类型")
    if not isinstance(keys, (list, tuple)) or not keys:
        return (0, "keys 必填")
    cfg = load_cfg()
    entries = cfg.get("entries", [])
    nk = [os.path.normpath(_strip_quotes(k).replace("/", "\\")) for k in keys]
    if kind == "folder":
        kept = [e for e in entries if not (
            e.get("type") in (None, "path")
            and os.path.normpath(e.get("path", "").replace("/", "\\")) in nk
        )]
    else:
        kept = [e for e in entries if not (
            e.get("type") == kind
            and os.path.normpath(e.get("target", "").replace("/", "\\")) in nk
        )]
    removed = len(entries) - len(kept)
    if removed == 0:
        return (0, "未找到匹配入口")
    cfg["entries"] = kept
    save_cfg(cfg)
    return (removed, None)


def rename_group(kind, old, new):
    """把指定类型下所有 group==old 的入口分组改名为 new（new 空 = 未分组）。返回改动条数。"""
    if kind not in ("folder", "app", "url"):
        return 0
    cfg = load_cfg()
    entries = cfg.get("entries", [])
    old = (old or "").strip()
    new = (new or "").strip()
    n = 0
    for e in entries:
        is_kind = (e.get("type") == kind) or (kind == "folder" and e.get("type") in (None, "path"))
        if is_kind and (e.get("group") or "").strip() == old:
            e["group"] = new
            n += 1
    if n:
        save_cfg(cfg)
    return n


def scan_entry(entry, vault_root, vault_id):
    """扫一个入口的直接子项，返回 (children, abspath)。"""
    raw = entry.get("path", "")
    abspath = os.path.abspath(raw) if not os.path.isabs(raw) else raw
    try:
        names = sorted(os.listdir(abspath))
    except (OSError, FileNotFoundError):
        names = []
    children = []
    for n in names:
        if n.startswith("."):
            continue
        p = os.path.join(abspath, n)
        try:
            st = os.stat(p)
        except OSError:
            continue
        is_dir = os.path.isdir(p)
        children.append({
            "name": n,
            "path": p,
            "is_dir": is_dir,
            "mtime": datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M"),
            "link": make_link(p, vault_root, vault_id),
        })
    children.sort(key=lambda c: (not c["is_dir"], c["mtime"]), reverse=True)
    return children[:MAX_CHILDREN], abspath


def is_under_any(target, roots):
    """判断 target 是否在 roots 任一目录之下（用于白名单校验）。"""
    t = os.path.normpath(target).lower()
    for r in roots:
        rr = os.path.normpath(r).lower()
        if t == rr or t.startswith(rr + os.sep):
            return True
    return False


def load_todo():
    try:
        with open(TODO_PATH, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return []


def save_todo(data):
    os.makedirs(DATA_DIR, exist_ok=True)  # 双保险：目录缺失时自愈
    with open(TODO_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_index_html():
    """读取 static/index.html（前端视图，已从 Python 解耦为独立文件）。"""
    try:
        with open(STATIC_HTML, encoding="utf-8") as fh:
            return fh.read()
    except OSError:
        return "<h1>index.html not found</h1>"
