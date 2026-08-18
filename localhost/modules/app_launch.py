# -*- coding: utf-8 -*-
"""软件快速启动模块（app）。

- GET /api/app/list   : 返回 type=app 入口（白名单）
- POST /api/app/launch {target} : 服务端 subprocess 拉起 exe/lnk/cmd（必须白名单）
- POST /api/app/add {name,target,group}            : 新增
- POST /api/app/update {oldKey,name,target,group}  : 编辑（按原 target 定位）
- POST /api/app/delete {target} | {keys:[...]}     : 删除 / 批量删除
- POST /api/app/rename-group {old,new}            : 分组重命名
v1 不做命令/脚本（带参数的进阶形态）。
"""
import os
import subprocess
from . import core

NAME = "app_launch"
TAB = {"id": "launch", "label": "启动", "icon": "rocket",       # 与 url_entry 共享『启动』Tab
       "kind": "custom", "storage": "entries", "mergeFrom": ["app", "url"],
       "fields": [
           {"key": "name", "label": "名称", "type": "text"},
           {"key": "target", "label": "目标", "type": "text"},
           {"key": "note", "label": "备注", "type": "text"},
           {"key": "added", "label": "添加日期", "type": "date"},
           {"key": "group", "label": "分组", "type": "text"},
       ]}


def handle_list(ctx):
    cfg = core.load_cfg()
    items = [e for e in cfg.get("entries", []) if e.get("type") == "app"]
    ctx.ok({"entries": [
        {"name": e.get("name", ""), "target": e.get("target", ""), "group": e.get("group", ""), "note": e.get("note", ""), "added": e.get("added", "")}
        for e in items
    ]})


def handle_add(ctx):
    if not isinstance(ctx.body, dict):
        return ctx.err(400, "参数格式错误")
    ok, err = core.add_entry("app", ctx.body)
    if not ok:
        return ctx.err(400, err)
    ctx.ok({"ok": True})


def handle_update(ctx):
    if not isinstance(ctx.body, dict):
        return ctx.err(400, "参数格式错误")
    old = (ctx.body.get("oldKey") or "").strip()
    ok, err = core.update_entry("app", old, ctx.body)
    if not ok:
        return ctx.err(400, err)
    ctx.ok({"ok": True})


def handle_delete(ctx):
    body = ctx.body if isinstance(ctx.body, dict) else {}
    keys = body.get("keys")
    if isinstance(keys, list) and keys:
        n, err = core.delete_entries("app", keys)
        if err:
            return ctx.err(400, err)
        return ctx.ok({"ok": True, "count": n})
    ok, err = core.delete_entry("app", body.get("target", ""))
    if not ok:
        return ctx.err(400, err)
    ctx.ok({"ok": True})


def handle_rename_group(ctx):
    body = ctx.body if isinstance(ctx.body, dict) else {}
    old = (body.get("old") or "").strip()
    new = (body.get("new") or "").strip()
    n = core.rename_group("app", old, new)
    ctx.ok({"ok": True, "count": n})


def handle_launch(ctx):
    raw = (ctx.body or {}).get("target", "") if isinstance(ctx.body, dict) else ""
    if not raw:
        return ctx.err(400, "target 必填")
    target = os.path.normpath(raw.strip('"').replace("/", "\\"))
    cfg = core.load_cfg()
    allowed = [os.path.normpath(e["target"]) for e in cfg.get("entries", [])
               if e.get("type") == "app" and e.get("target")]
    if target not in allowed:
        return ctx.err(403, "该软件不在白名单内（必须来自 entries.json）")
    try:
        subprocess.Popen([target])
        ctx.ok({"ok": True, "target": target})
    except Exception as e:
        ctx.err(500, str(e))


def routes():
    return {
        "/api/app/list": handle_list,
        "/api/app/add": handle_add,
        "/api/app/update": handle_update,
        "/api/app/delete": handle_delete,
        "/api/app/rename-group": handle_rename_group,
        "/api/app/launch": handle_launch,
    }
