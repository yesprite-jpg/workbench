# -*- coding: utf-8 -*-
"""备份/恢复模块（backup）。

按 Tab 维度导出/导入数据，解决「工作台改动后路径记录与待办丢失」的痛点。

- GET  /api/export?tab=folder|launch|todo  : 导出该 Tab 对应数据为 JSON
- POST /api/import?tab=folder|launch|todo  : 整表替换导入（body 需含 {items:[...]}）

tab 与存储的映射（与 core.py / folder_entry.py / app_launch.py / url_entry.py 保持一致）：
- folder -> entries.json 中无 type 或 type='path' 的入口（core.py 历史上 folder 不存 type）
- launch -> entries.json 中 type in ('app','url') 的入口
- todo   -> todo.json 全量

导入策略为「整表替换」：导入时先把该 Tab 在存储中对应的现有项清空，再写入文件内容。
这样备份/恢复语义最干净，配合前端导出即可随时留存、一键还原。
"""
from . import core, notes
import datetime


def _is_folder(e):
    """与 core.py / folder_entry.py 保持一致：folder 条目无 type 或 type='path'。"""
    t = e.get("type")
    return t is None or t == "path"


def _is_launch(e):
    t = e.get("type")
    return t in ("app", "url")


TAB_FILTERS = {
    "folder": _is_folder,
    "launch": _is_launch,
}


def _tab_from_query(ctx):
    return (ctx.query.get("tab", [""])[0] or "").strip()


def _normalize_entry(e):
    """导出前清洗：去掉运行时填充的 count/link 等字段，保留可持久化的核心字段。"""
    if not isinstance(e, dict):
        return e
    t = e.get("type")
    if _is_folder(e):
        return {
            "name": e.get("name", ""),
            "path": e.get("path", ""),
            "group": e.get("group", ""),
        }
    if t in ("app", "url"):
        return {
            "name": e.get("name", ""),
            "target": e.get("target", ""),
            "group": e.get("group", ""),
            "note": e.get("note", ""),
            "added": e.get("added", ""),
            "type": t,
        }
    return dict(e)


def handle_export(ctx):
    tab = _tab_from_query(ctx)
    if tab == "todo":
        items = core.load_todo()
    elif tab == "notes":
        items = notes.load_notes()
    elif tab in TAB_FILTERS:
        items = [_normalize_entry(e) for e in core.load_cfg().get("entries", []) if TAB_FILTERS[tab](e)]
    else:
        return ctx.err(400, "未知 tab（应为 folder/launch/todo/notes）")
    return ctx.ok({
        "tab": tab,
        "exported_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "items": items,
    })


def handle_import(ctx):
    tab = _tab_from_query(ctx)
    body = ctx.body if isinstance(ctx.body, dict) else {}
    items = body.get("items")
    if not isinstance(items, list):
        return ctx.err(400, "body.items 必须是数组")

    if tab == "todo":
        core.save_todo(items)
        return ctx.ok({"ok": True, "count": len(items)})

    if tab == "notes":
        notes.save_notes(items)
        return ctx.ok({"ok": True, "count": len(items)})

    if tab in TAB_FILTERS:
        cfg = core.load_cfg()
        filt = TAB_FILTERS[tab]
        kept = [e for e in cfg.get("entries", []) if not filt(e)]
        cfg["entries"] = kept + items
        core.save_cfg(cfg)
        return ctx.ok({"ok": True, "count": len(items)})

    return ctx.err(400, "未知 tab（应为 folder/launch/todo/notes）")


def routes():
    return {
        "/api/export": handle_export,
        "/api/import": handle_import,
    }
