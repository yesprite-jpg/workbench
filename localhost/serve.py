#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""workbench 本地服务 —— 纯中台（hub）。

职责只做三件事：
1. 提供静态前端（static/index.html）
2. 合并 modules/ 的路由表并分发请求
3. 提供 /api/manifest（前端据此动态渲染 Tab）

所有业务逻辑都在 localhost/modules/xxx.py，本文件零业务。
启动：双击 启动.cmd  （或 .venv/Scripts/python.exe serve.py）
停止：关闭服务窗口 / Ctrl+C
"""
import json
import urllib.parse
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from modules import core, get_routes, get_tabs

ROUTES = get_routes()


class Ctx:
    """一次请求的上下文，传给模块 handler。模块通过它读参数、回响应、读配置。"""
    def __init__(self, handler, method, parsed, query, body):
        self.h = handler
        self.method = method
        self.parsed = parsed
        self.query = query
        self.body = body

    def send(self, code, body, ctype="application/json; charset=utf-8"):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.h.send_response(code)
        self.h.send_header("Content-Type", ctype)
        self.h.send_header("Content-Length", str(len(body)))
        self.h.end_headers()
        self.h.wfile.write(body)

    def ok(self, obj):
        self.send(200, json.dumps(obj, ensure_ascii=False))

    def err(self, code, msg):
        self.send(code, json.dumps({"error": msg}, ensure_ascii=False))


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        # 禁止浏览器缓存（尤其 index.html），避免前端改动后用户一直看到旧版
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        self.end_headers()
        self.wfile.write(body)

    def _dispatch(self, method):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path in ("/", "/index.html"):
            return self._send(200, core.load_index_html(), "text/html; charset=utf-8")
        if parsed.path == "/api/manifest":
            return self._send(200, json.dumps(get_tabs(), ensure_ascii=False), "application/json; charset=utf-8")
        fn = ROUTES.get(parsed.path)
        if not fn:
            return self._send(404, "not found", "text/plain; charset=utf-8")
        query = urllib.parse.parse_qs(parsed.query)
        body = None
        if method == "POST":
            try:
                length = int(self.headers.get("Content-Length", 0))
                raw = self.rfile.read(length) if length else b"{}"
                body = json.loads(raw.decode("utf-8"))
            except Exception:
                body = None
        ctx = Ctx(self, method, parsed, query, body)
        try:
            fn(ctx)
        except Exception as e:  # 模块异常统一兜底，避免服务崩
            ctx.err(500, str(e))

    def do_GET(self):
        self._dispatch("GET")

    def do_POST(self):
        self._dispatch("POST")

    def log_message(self, *args):
        pass


def main():
    server = ThreadingHTTPServer(("127.0.0.1", core.PORT), Handler)
    print(f"workbench 本地服务已启动： http://localhost:{core.PORT}")
    print("关闭此窗口 或 按 Ctrl+C 停止")
    try:
        webbrowser.open(f"http://localhost:{core.PORT}/")
    except Exception:
        pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止")
        server.shutdown()


if __name__ == "__main__":
    main()
