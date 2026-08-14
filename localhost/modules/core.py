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
import urllib.parse
import datetime

HERE = os.path.dirname(os.path.abspath(__file__))          # localhost/modules
PROJECT_ROOT = os.path.dirname(HERE)                        # localhost
ENTRIES_PATH = os.path.join(PROJECT_ROOT, "entries.json")
TODO_PATH = os.path.join(PROJECT_ROOT, "todo.json")
STATIC_HTML = os.path.join(PROJECT_ROOT, "static", "index.html")
PORT = 8765
MAX_CHILDREN = 60
MD_SCAN_DEPTH = 3

# 进程内临时允许集：临时入口经 /api/allow 注册，不落盘、不污染 entries.json
ALLOWED_EXTRA = set()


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
    return os.path.abspath(abspath).replace("\\", "/").replace(" ", "%20") and "file:///" + abspath.replace("\\", "/")


def load_cfg():
    with open(ENTRIES_PATH, encoding="utf-8") as f:
        return json.load(f)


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
    with open(TODO_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_index_html():
    """读取 static/index.html（前端视图，已从 Python 解耦为独立文件）。"""
    try:
        with open(STATIC_HTML, encoding="utf-8") as fh:
            return fh.read()
    except OSError:
        return "<h1>index.html not found</h1>"
