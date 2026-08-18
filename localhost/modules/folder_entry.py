# -*- coding: utf-8 -*-
"""文件夹入口模块（path）。

- GET /api/folder/list  : 返回所有 type=path 入口（含分组/路径/链接/文件数）
- GET /api/folder/drawer?path= : 项目资料抽屉的文件列表
- POST /api/open  {path} : 服务端 subprocess 拉 explorer.exe 弹资源管理器（白名单）
- POST /api/allow {path} : 临时入口注册进进程内白名单（不落盘）
- GET /api/scan?path=    : 无白名单扫一次（供临时入口拉真实子项）
- POST /api/folder/add {name,path,group}           : 新增
- POST /api/folder/update {oldKey,name,path,group} : 编辑（按原 path 定位）
- POST /api/folder/delete {path} | {keys:[...]}    : 删除 / 批量删除
- POST /api/folder/rename-group {old,new}         : 分组重命名（空 new=未分组）
URI 坑全部锁在 core.make_link / find_vault_id。
"""
import os
import subprocess
import datetime
from . import core

NAME = "folder_entry"
TAB = {"id": "folder", "label": "文件夹", "icon": "folder",
       "kind": "entries", "storage": "entries", "mergeFrom": None,
       "fields": [
           {"key": "name", "label": "名称", "type": "text"},
           {"key": "path", "label": "路径", "type": "path"},
           {"key": "group", "label": "分组", "type": "text"},
       ]}


def _vault():
    cfg = core.load_cfg()
    vr = cfg.get("vault_root", "")
    vid = core.find_vault_id(vr) or cfg.get("vault_name", "")
    return cfg, vr, vid


def _path_entries():
    cfg = core.load_cfg()
    return [e for e in cfg.get("entries", []) if not e.get("type") or e.get("type") == "path"]


def handle_list(ctx):
    cfg, vr, vid = _vault()
    items = []
    for e in _path_entries():
        children, abspath = core.scan_entry(e, vr, vid)
        items.append({
            "name": e.get("name", abspath),
            "group": e.get("group", ""),
            "path": abspath,
            "link": core.make_link(abspath, vr, vid),
            "count": len(children),
        })
    ctx.ok({"entries": items})


def handle_add(ctx):
    if not isinstance(ctx.body, dict):
        return ctx.err(400, "参数格式错误")
    ok, err = core.add_entry("folder", ctx.body)
    if not ok:
        return ctx.err(400, err)
    ctx.ok({"ok": True})


def handle_update(ctx):
    if not isinstance(ctx.body, dict):
        return ctx.err(400, "参数格式错误")
    old = (ctx.body.get("oldKey") or "").strip()
    ok, err = core.update_entry("folder", old, ctx.body)
    if not ok:
        return ctx.err(400, err)
    ctx.ok({"ok": True})


def handle_delete(ctx):
    body = ctx.body if isinstance(ctx.body, dict) else {}
    keys = body.get("keys")
    if isinstance(keys, list) and keys:
        n, err = core.delete_entries("folder", keys)
        if err:
            return ctx.err(400, err)
        return ctx.ok({"ok": True, "count": n})
    ok, err = core.delete_entry("folder", body.get("path", ""))
    if not ok:
        return ctx.err(400, err)
    ctx.ok({"ok": True})


def handle_rename_group(ctx):
    body = ctx.body if isinstance(ctx.body, dict) else {}
    old = (body.get("old") or "").strip()
    new = (body.get("new") or "").strip()
    n = core.rename_group("folder", old, new)
    ctx.ok({"ok": True, "count": n})


def handle_drawer(ctx):
    p = (ctx.query.get("path", [""])[0] or "").strip()
    if not p:
        return ctx.err(400, "path 必填")
    target = os.path.normpath(p.strip('"').replace("/", "\\"))
    if not os.path.isdir(target):
        return ctx.err(404, "不是目录或不存在")
    cfg, vr, vid = _vault()
    children, _ = core.scan_entry({"path": target}, vr, vid)
    ctx.ok({
        "name": os.path.basename(target) or target,
        "path": target,
        "files": children,
    })


def _path_from_ctx(ctx):
    raw = ""
    if isinstance(ctx.body, dict):
        raw = ctx.body.get("path", "")
    if not raw and ctx.method == "GET":
        raw = ctx.query.get("path", [""])[0]
    return raw


def handle_open(ctx):
    raw = _path_from_ctx(ctx)
    if not raw:
        return ctx.err(400, "path 必填")
    target = os.path.normpath(raw.strip('"').replace("/", "\\"))
    cfg = core.load_cfg()
    roots = [os.path.abspath(e["path"]) for e in cfg.get("entries", []) if e.get("path")]
    roots += list(core.ALLOWED_EXTRA)
    if not core.is_under_any(target, roots):
        return ctx.err(403, "路径不在白名单内（必须落在 entries.json 入口之下）")
    if not os.path.exists(target):
        return ctx.err(404, "路径不存在")
    try:
        subprocess.Popen(["explorer.exe", os.path.normpath(target)])
        ctx.ok({"ok": True, "path": target})
    except Exception as e:
        ctx.err(500, str(e))


def handle_allow(ctx):
    raw = _path_from_ctx(ctx)
    if not raw:
        return ctx.err(400, "path 必填")
    core.ALLOWED_EXTRA.add(os.path.normpath(raw.strip('"').replace("/", "\\")))
    ctx.ok({"ok": True, "allowed": len(core.ALLOWED_EXTRA)})


def handle_scan(ctx):
    p = (ctx.query.get("path", [""])[0] or "").strip()
    if not p:
        return ctx.err(400, "path 必填")
    target = os.path.normpath(p.strip('"').replace("/", "\\"))
    if not os.path.isdir(target):
        return ctx.err(404, "不是目录或不存在")
    cfg, vr, vid = _vault()
    children, _ = core.scan_entry({"path": target}, vr, vid)
    ctx.ok(children)


def routes():
    return {
        "/api/folder/list": handle_list,
        "/api/folder/add": handle_add,
        "/api/folder/update": handle_update,
        "/api/folder/delete": handle_delete,
        "/api/folder/rename-group": handle_rename_group,
        "/api/folder/drawer": handle_drawer,
        "/api/open": handle_open,
        "/api/allow": handle_allow,
        "/api/scan": handle_scan,
    }
