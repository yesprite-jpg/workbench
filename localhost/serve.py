#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""folder-launcher localhost 版：常驻服务 + 实时刷新目录。

与 file:// 版（launcher.html / generate_launcher.py）并存、互不影响：
- 本脚本读同目录 entries.json（F:/workbench/localhost/entries.json），
  默认不修改它；只有你在页面点“保存到配置”才写。
- 每次 GET /api/entries 都重新扫描目录 => 页面实时反映文件夹变化（无需重跑生成器）。
- 智能打开逻辑与 file:// 版一致：库内 obsidian://（file= + 去 .md + %2F 编码）、库外 file://。

启动：双击 启动.cmd   （或自己跑  python serve.py）
停止：关闭服务窗口 / Ctrl+C
"""
import json
import os
import pathlib
import urllib.parse
import datetime
import webbrowser
import subprocess
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRIES = os.path.join(HERE, "entries.json")   # 本目录配置（localhost 单一真源；默认只读，页面“保存到配置”才写）
PORT = 8765
MAX_CHILDREN = 60
ALLOWED_EXTRA = set()  # 进程内临时允许集：临时入口路径经 POST /api/allow 注册，不落盘、不污染 entries.json
MD_SCAN_DEPTH = 3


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


def most_recent_md(folder):
    """在 folder 内（限深度）找最近修改的 .md，用于库内文件夹入口的 obsidian:// 落点。"""
    best = None
    best_t = 0.0
    for root, dirs, files in os.walk(folder):
        depth = root[len(folder):].count(os.sep)
        if depth > MD_SCAN_DEPTH:
            dirs[:] = []
            continue
        for f in files:
            if not f.lower().endswith(".md"):
                continue
            p = os.path.join(root, f)
            try:
                t = os.path.getmtime(p)
            except OSError:
                continue
            if t > best_t:
                best_t = t
                best = p
    return best


def make_link(abspath, vault_root, vault_id):
    """智能打开：
    - 库内 .md 文件 -> obsidian://（跳 Obsidian 打开具体笔记）
    - 库内文件夹 / 库外任意 -> file://（前端 JS 转 path 调 /api/open，弹资源管理器）
    obsidian:// URI 规则（help.obsidian.md/Advanced+topics/Using+obsidian+URI）：
      - file= vault 内相对路径（md 省略 .md）
      - path= 必须是*绝对*路径且会忽略 vault/file（错用相对路径报 Vault not found）
      - / 应编码为 %2F
    旧版本：库内文件夹也走 obsidian:// + most_recent_md() 跳最近修改笔记，语义错位被用户反馈。
    """
    ar = abspath.replace("\\", "/").lower().rstrip("/")
    vr = vault_root.replace("\\", "/").lower().rstrip("/")
    if ar == vr or ar.startswith(vr + "/"):
        # 库内：仅 .md 文件走 obsidian://，文件夹一律 file://（弹资源管理器）
        if os.path.isfile(abspath) and abspath.lower().endswith(".md"):
            rel = abspath[len(vault_root):].lstrip("\\/").replace("\\", "/")
            rel = rel[:-3]  # 去 .md
            return "obsidian://open?vault=%s&file=%s" % (
                urllib.parse.quote(vault_id, safe=""),
                urllib.parse.quote(rel, safe=""),
            )
    return pathlib.Path(abspath).as_uri()


def load_cfg():
    with open(ENTRIES, encoding="utf-8") as f:
        return json.load(f)


def scan(entry, vault_root, vault_id):
    raw = entry["path"]
    abspath = os.path.abspath(raw) if not os.path.isabs(raw) else raw
    children = []
    try:
        names = sorted(os.listdir(abspath))
    except (OSError, FileNotFoundError):
        names = []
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
    children.sort(key=lambda c: c["mtime"], reverse=True)
    children.sort(key=lambda c: c["is_dir"], reverse=True)
    return {
        "name": entry.get("name", abspath),
        "group": entry.get("group", ""),
        "path": abspath,
        "link": make_link(abspath, vault_root, vault_id),
        "count": len(children),
        "children": children[:MAX_CHILDREN],
    }


def build_entries():
    """实时扫描：每次调用都重新读配置 + 重扫目录。"""
    cfg = load_cfg()
    vault_root = cfg.get("vault_root", "")
    vault_id = find_vault_id(vault_root) or cfg.get("vault_name", "")
    return [scan(e, vault_root, vault_id) for e in cfg.get("entries", [])]


INDEX_HTML_PATH = os.path.join(HERE, "static", "index.html")

def load_index_html():
    """读取 static/index.html（前端视图，已从 Python 字符串解耦为独立文件，便于 UI 调整）。"""
    try:
        with open(INDEX_HTML_PATH, encoding="utf-8") as fh:
            return fh.read()
    except OSError:
        return "<h1>index.html not found</h1>"


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _is_under_any(self, target, roots):
        """判断 target 是否在 roots 任一目录之下（用于 /api/open 的白名单校验）。"""
        t = os.path.normpath(target).lower()
        for r in roots:
            rr = os.path.normpath(r).lower()
            if t == rr or t.startswith(rr + os.sep):
                return True
        return False

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path in ("/", "/index.html"):
            self._send(200, load_index_html(), "text/html; charset=utf-8")
        elif parsed.path == "/api/entries":
            try:
                data = build_entries()
                self._send(200, json.dumps(data, ensure_ascii=False), "application/json; charset=utf-8")
            except Exception as e:
                self._send(500, json.dumps({"error": str(e)}, ensure_ascii=False), "application/json; charset=utf-8")
        elif parsed.path == "/api/scan":
            # 给临时入口用：无白名单、任意路径，扫一次返回 children。
            # 区别于 /api/entries：那条只扫 entries.json 里的入口，且每次请求都重扫。
            qs = urllib.parse.parse_qs(parsed.query)
            raw = (qs.get("path", [""])[0] or "").strip()
            if not raw:
                self._send(400, json.dumps({"error": "path 必填"}, ensure_ascii=False), "application/json; charset=utf-8")
                return
            target = os.path.normpath(raw.strip('"').replace("/", os.sep))
            if not os.path.isdir(target):
                self._send(404, json.dumps({"error": "不是目录或不存在"}, ensure_ascii=False), "application/json; charset=utf-8")
                return
            try:
                cfg = load_cfg()
                vault_root = cfg.get("vault_root", "")
                vault_id = find_vault_id(vault_root) or cfg.get("vault_name", "")
                entry = {"name": os.path.basename(target) or target, "path": target}
                item = scan(entry, vault_root, vault_id)
                self._send(200, json.dumps(item["children"], ensure_ascii=False), "application/json; charset=utf-8")
            except Exception as e:
                self._send(500, json.dumps({"error": str(e)}, ensure_ascii=False), "application/json; charset=utf-8")
        elif parsed.path == "/api/open":
            # 浏览器不能拉起本地程序，但服务端 python 可以。
            # 用 subprocess.Popen('explorer.exe', path) 弹资源管理器。
            # 安全：path 必须落在已配置的入口路径之下（白名单）。
            qs = urllib.parse.parse_qs(parsed.query)
            raw = (qs.get("path", [""])[0] or "").strip()
            if not raw:
                self._send(400, json.dumps({"error": "path 必填"}, ensure_ascii=False), "application/json; charset=utf-8")
                return
            # 路径规范化（去引号、还原盘符斜杠）
            target = os.path.normpath(raw.strip('"').replace("/", os.sep))
            cfg = load_cfg()
            roots = [os.path.abspath(e["path"]) for e in cfg.get("entries", []) if e.get("path")]
            roots += list(ALLOWED_EXTRA)
            if not self._is_under_any(target, roots):
                self._send(403, json.dumps({"error": "路径不在白名单内（必须落在 entries.json 入口之下）"}, ensure_ascii=False), "application/json; charset=utf-8")
                return
            if not os.path.exists(target):
                self._send(404, json.dumps({"error": "路径不存在"}, ensure_ascii=False), "application/json; charset=utf-8")
                return
            try:
                # explorer.exe 接受目录或文件路径；目录会直接弹出资源管理器
                subprocess.Popen(["explorer.exe", os.path.normpath(target)])
                self._send(200, json.dumps({"ok": True, "path": target}, ensure_ascii=False), "application/json; charset=utf-8")
            except Exception as e:
                self._send(500, json.dumps({"error": str(e)}, ensure_ascii=False), "application/json; charset=utf-8")
        else:
            self._send(404, "not found", "text/plain; charset=utf-8")

    def do_POST(self):
        if self.path == "/api/allow":
            try:
                length = int(self.headers.get("Content-Length", 0))
                raw = self.rfile.read(length) if length else b"{}"
                payload = json.loads(raw.decode("utf-8"))
                p = (payload.get("path") or "").strip()
                if not p:
                    self._send(400, json.dumps({"error": "path 必填"}, ensure_ascii=False), "application/json; charset=utf-8")
                    return
                ALLOWED_EXTRA.add(os.path.normpath(p.strip('"').replace("/", os.sep)))
                self._send(200, json.dumps({"ok": True, "allowed": len(ALLOWED_EXTRA)}, ensure_ascii=False), "application/json; charset=utf-8")
            except Exception as e:
                self._send(500, json.dumps({"error": str(e)}, ensure_ascii=False), "application/json; charset=utf-8")
        elif self.path == "/api/add_entry":
            try:
                length = int(self.headers.get("Content-Length", 0))
                raw = self.rfile.read(length) if length else b"{}"
                payload = json.loads(raw.decode("utf-8"))
                new_entries = payload.get("entries", [])
                if not isinstance(new_entries, list) or not new_entries:
                    self._send(400, json.dumps({"error": "entries 必填且非空"}, ensure_ascii=False), "application/json; charset=utf-8")
                    return
                cfg = load_cfg()
                cfg.setdefault("entries", [])
                for ne in new_entries:
                    nm = (ne.get("name") or "").strip()
                    pt = (ne.get("path") or "").strip()
                    if not nm or not pt:
                        continue
                    cfg["entries"].append({"name": nm, "path": pt, "group": (ne.get("group") or "").strip()})
                with open(ENTRIES, "w", encoding="utf-8") as f:
                    json.dump(cfg, f, ensure_ascii=False, indent=2)
                self._send(200, json.dumps({"ok": True}, ensure_ascii=False), "application/json; charset=utf-8")
            except Exception as e:
                self._send(500, json.dumps({"error": str(e)}, ensure_ascii=False), "application/json; charset=utf-8")
        else:
            self._send(404, "not found", "text/plain; charset=utf-8")

    def log_message(self, *args):
        pass


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"folder-launcher 本地服务已启动： http://localhost:{PORT}")
    print("关闭此窗口 或 按 Ctrl+C 停止")
    try:
        webbrowser.open(f"http://localhost:{PORT}/")
    except Exception:
        pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止")
        server.shutdown()


if __name__ == "__main__":
    main()
