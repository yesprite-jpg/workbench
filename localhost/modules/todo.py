# -*- coding: utf-8 -*-
"""待办模块（todo）。独立存储 todo.json，不与任何 vault 耦合。

- GET  /api/todo           : 列表
- POST /api/todo/add       : 新增 {title, due?, group?}
- POST /api/todo/update    : 改 {id, title?|done?|due?|group?}
- POST /api/todo/delete    : 删 {id}
- POST /api/todo/reorder   : 拖拽排序 {order:[id,...]}（顺序即优先级）
v1 不做优先级/备注字段（数据留扩展位）。
"""
import json
from . import core

NAME = "todo"
TAB = {"id": "todo", "label": "待办", "icon": "check-square",
       "kind": "todo", "storage": "todo", "mergeFrom": None,
       "fields": [
           {"key": "title", "label": "标题", "type": "text"},
           {"key": "due", "label": "截止", "type": "date"},
           {"key": "group", "label": "分组", "type": "text"},
       ]}


def _next_id(items):
    n = 0
    for it in items:
        if isinstance(it.get("id"), str) and it["id"].startswith("t"):
            try:
                n = max(n, int(it["id"][1:]))
            except ValueError:
                pass
    return "t%d" % (n + 1)


def handle_list(ctx):
    ctx.ok({"items": core.load_todo()})


def handle_add(ctx):
    b = ctx.body or {}
    title = (b.get("title") or "").strip()
    if not title:
        return ctx.err(400, "title 必填")
    items = core.load_todo()
    item = {
        "id": _next_id(items),
        "title": title,
        "done": False,
        "due": b.get("due") or None,
        "group": b.get("group") or None,
    }
    items.append(item)
    core.save_todo(items)
    ctx.ok({"item": item})


def handle_update(ctx):
    b = ctx.body or {}
    iid = b.get("id", "")
    items = core.load_todo()
    for it in items:
        if it["id"] == iid:
            for k in ("title", "done", "due", "group"):
                if k in b:
                    it[k] = b[k]
            core.save_todo(items)
            return ctx.ok({"item": it})
    ctx.err(404, "未找到该待办")


def handle_delete(ctx):
    iid = ((ctx.body or {}).get("id", "")) or (ctx.query.get("id", [""])[0])
    items = [i for i in core.load_todo() if i["id"] != iid]
    core.save_todo(items)
    ctx.ok({"ok": True})


def handle_reorder(ctx):
    order = (ctx.body or {}).get("order", [])
    items = core.load_todo()
    m = {i["id"]: i for i in items}
    new = [m[i] for i in order if i in m]
    for i in items:  # 不在 order 里的（异常）保留在末尾
        if i["id"] not in order:
            new.append(i)
    core.save_todo(new)
    ctx.ok({"items": new})


def routes():
    return {
        "/api/todo": handle_list,
        "/api/todo/add": handle_add,
        "/api/todo/update": handle_update,
        "/api/todo/delete": handle_delete,
        "/api/todo/reorder": handle_reorder,
    }
