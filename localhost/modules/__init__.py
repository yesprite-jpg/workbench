# -*- coding: utf-8 -*-
"""模块注册中心（显式 > 自动发现）。

新增一个功能 = 新建 modules/xxx.py（导出 NAME / TAB / routes()），在此 import 并加入 MODULES。
server.py 不写任何业务路由，只合并这里的 routes() 与 get_tabs()。
"""
from . import folder_entry, app_launch, url_entry, todo, backup, notes

MODULES = [folder_entry, app_launch, url_entry, todo, notes]


def get_routes():
    """合并所有模块的路由表（path -> handler(ctx)）。"""
    routes = {}
    for m in MODULES:
        routes.update(m.routes())
    routes.update(backup.routes())  # 非 Tab 模块，仅贡献路由，不进 get_tabs
    return routes


def get_tabs():
    """聚合 Tab 元数据；同一 TAB.id 的多个模块合并到一个 Tab（如 app+url 共享『启动』）。
    透出解耦契约字段 kind/fields/mergeFrom/storage（阶段①：manifest 驱动前端渲染）。"""
    tabs = {}
    order = []
    for m in MODULES:
        t = m.TAB
        if t["id"] not in tabs:
            tabs[t["id"]] = {
                "id": t["id"], "label": t["label"], "icon": t["icon"],
                "kind": t.get("kind"), "fields": t.get("fields"),
                "mergeFrom": t.get("mergeFrom"), "storage": t.get("storage"),
                "modules": [],
            }
            order.append(t["id"])
        if m.NAME not in tabs[t["id"]]["modules"]:
            tabs[t["id"]]["modules"].append(m.NAME)
    return [tabs[i] for i in order]
