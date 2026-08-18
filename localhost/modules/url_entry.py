# -*- coding: utf-8 -*-
"""网址入口模块（url）。

- GET /api/url/list   : 返回 type=url 入口（白名单）
- POST /api/url/open {target} : 默认浏览器拉起（必须白名单）
- POST /api/url/add {name,target,group}            : 新增
- POST /api/url/update {oldKey,name,target,group}  : 编辑（按原 target 定位）
- POST /api/url/delete {target} | {keys:[...]}     : 删除 / 批量删除
- POST /api/url/rename-group {old,new}            : 分组重命名
与 app_launch 共享『启动』Tab。
"""
import webbrowser
from . import core

NAME = "url_entry"
TAB = {"id": "launch", "label": "启动", "icon": "rocket",       # 与 app_launch 共享『启动』Tab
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
    items = [e for e in cfg.get("entries", []) if e.get("type") == "url"]
    ctx.ok({"entries": [
        {"name": e.get("name", ""), "target": e.get("target", ""), "group": e.get("group", ""), "note": e.get("note", ""), "added": e.get("added", "")}
        for e in items
    ]})


def handle_add(ctx):
    if not isinstance(ctx.body, dict):
        return ctx.err(400, "参数格式错误")
    ok, err = core.add_entry("url", ctx.body)
    if not ok:
        return ctx.err(400, err)
    ctx.ok({"ok": True})


def handle_update(ctx):
    if not isinstance(ctx.body, dict):
        return ctx.err(400, "参数格式错误")
    old = (ctx.body.get("oldKey") or "").strip()
    ok, err = core.update_entry("url", old, ctx.body)
    if not ok:
        return ctx.err(400, err)
    ctx.ok({"ok": True})


def handle_delete(ctx):
    body = ctx.body if isinstance(ctx.body, dict) else {}
    keys = body.get("keys")
    if isinstance(keys, list) and keys:
        n, err = core.delete_entries("url", keys)
        if err:
            return ctx.err(400, err)
        return ctx.ok({"ok": True, "count": n})
    ok, err = core.delete_entry("url", body.get("target", ""))
    if not ok:
        return ctx.err(400, err)
    ctx.ok({"ok": True})


def handle_rename_group(ctx):
    body = ctx.body if isinstance(ctx.body, dict) else {}
    old = (body.get("old") or "").strip()
    new = (body.get("new") or "").strip()
    n = core.rename_group("url", old, new)
    ctx.ok({"ok": True, "count": n})


def handle_open(ctx):
    raw = (ctx.body or {}).get("target", "") if isinstance(ctx.body, dict) else ""
    if not raw:
        return ctx.err(400, "target 必填")
    cfg = core.load_cfg()
    allowed = [e.get("target", "") for e in cfg.get("entries", [])
               if e.get("type") == "url" and e.get("target")]
    if raw not in allowed:
        return ctx.err(403, "该网址不在白名单内（必须来自 entries.json）")
    try:
        webbrowser.open(raw)
        ctx.ok({"ok": True, "target": raw})
    except Exception as e:
        ctx.err(500, str(e))


def routes():
    return {
        "/api/url/list": handle_list,
        "/api/url/add": handle_add,
        "/api/url/update": handle_update,
        "/api/url/delete": handle_delete,
        "/api/url/rename-group": handle_rename_group,
        "/api/url/open": handle_open,
    }
