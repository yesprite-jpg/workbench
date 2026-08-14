#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""folder-launcher 生成器。

读取 entries.json -> 扫描每个路径的直接子项 -> 烤出单文件 launcher.html。
运行时零本机 IO；要刷新内容就重跑本脚本：  python generate_launcher.py
"""
import json
import os
import pathlib
import urllib.parse
import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRIES = os.path.join(HERE, "entries.json")
OUT = os.path.join(HERE, "launcher.html")
MAX_CHILDREN = 60
MD_SCAN_DEPTH = 3


def find_vault_id(vault_root):
    """在 Obsidian 全局注册表(%APPDATA%/obsidian/obsidian.json)里按路径找 vault 的内部 ID。
    Obsidian 的 obsidian:// URI 实际要的是这个 ID（实测名称不认，报 Vault not found）。
    找不到时返回 None，调用方回退到配置里的名称。"""
    appdata = os.environ.get('APPDATA') or os.path.expanduser('~/AppData/Roaming')
    cfg_path = os.path.join(appdata, 'obsidian', 'obsidian.json')
    if not os.path.isfile(cfg_path):
        return None
    try:
        with open(cfg_path, encoding='utf-8') as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError):
        return None
    vr_norm = vault_root.replace('\\', '/').rstrip('/').lower()
    for vid, info in (data.get('vaults') or {}).items():
        p = (info.get('path') or '').replace('\\', '/').rstrip('/').lower()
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
    """智能打开：库内 -> obsidian://，库外/兜底 -> file://。

    obsidian:// URI 规则（help.obsidian.md/Advanced+topics/Using+obsidian+URI）：
      - file= vault 内相对路径（md 文件省略 .md）
      - path= 必须是*绝对*路径（错用相对路径会报 Vault not found）
      - / 应编码为 %2F
    """
    ar = abspath.replace("\\", "/").lower().rstrip("/")
    vr = vault_root.replace("\\", "/").lower().rstrip("/")
    if ar == vr or ar.startswith(vr + "/"):
        rel = abspath[len(vault_root):].lstrip("\\/").replace("\\", "/")
        # md 文件按 Obsidian URI 规范省略 .md
        if os.path.isfile(abspath) and rel.lower().endswith(".md"):
            rel = rel[:-3]
        if os.path.isfile(abspath):
            link = "obsidian://open?vault=%s&file=%s" % (
                urllib.parse.quote(vault_id, safe=""),
                urllib.parse.quote(rel, safe=""),
            )
            return link
        note = most_recent_md(abspath)
        if note:
            reln = note[len(vault_root):].lstrip("\\/").replace("\\", "/")
            if reln.lower().endswith(".md"):
                reln = reln[:-3]
            return "obsidian://open?vault=%s&file=%s" % (
                urllib.parse.quote(vault_id, safe=""),
                urllib.parse.quote(reln, safe=""),
            )
        return pathlib.Path(abspath).as_uri()
    return pathlib.Path(abspath).as_uri()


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
    children.sort(key=lambda c: c["mtime"], reverse=True)   # 修改时间倒序
    children.sort(key=lambda c: c["is_dir"], reverse=True)  # 稳定排序：文件夹置顶
    return {
        "name": entry.get("name", abspath),
        "group": entry.get("group", ""),
        "path": abspath,
        "link": make_link(abspath, vault_root, vault_id),
        "count": len(children),
        "children": children[:MAX_CHILDREN],
    }


def render(entries, generated):
    data = json.dumps(entries, ensure_ascii=False)
    return TEMPLATE.replace("__DATA__", data).replace("__GEN__", generated)


TEMPLATE = r"""<!DOCTYPE html>
<!-- 本工作台通过 folder-launcher 生成器（本地静态方案）构建：配置+扫描+烤出单文件，运行时零本机 IO -->
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>文件夹入口工作台</title>
<style>
  :root{
    --bg:#f5f6f8; --panel:#ffffff; --text:#1f2430; --muted:#8a93a6;
    --line:#e6e9f0; --accent:#4f7cff; --accent-soft:#eaf0ff;
    --chip:#eef1f6; --folder:#f6b73c; --file:#7d8aa5; --shadow:0 1px 3px rgba(20,30,60,.08);
  }
  [data-theme="dark"]{
    --bg:#16181d; --panel:#1f2229; --text:#e6e9ef; --muted:#8b93a4;
    --line:#2c3039; --accent:#6b95ff; --accent-soft:#232b40;
    --chip:#262b35; --folder:#f6b73c; --file:#9aa6bd; --shadow:0 1px 3px rgba(0,0,0,.4);
  }
  *{box-sizing:border-box}
  body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei",sans-serif;
    background:var(--bg);color:var(--text);-webkit-text-size-adjust:100%}
  header{padding:20px 22px 14px;display:flex;align-items:center;gap:14px;flex-wrap:wrap}
  h1{font-size:20px;margin:0;font-weight:700;letter-spacing:.3px}
  .sub{color:var(--muted);font-size:12.5px;margin-top:2px}
  .spacer{flex:1}
  .search{display:flex;align-items:center;gap:8px;background:var(--panel);border:1px solid var(--line);
    border-radius:10px;padding:8px 12px;min-width:220px}
  .search input{border:0;outline:0;background:transparent;color:var(--text);font-size:15px;width:100%}
  .search svg{width:16px;height:16px;fill:var(--muted);flex:none}
  .iconbtn{border:1px solid var(--line);background:var(--panel);color:var(--text);border-radius:10px;
    padding:8px 12px;font-size:13px;cursor:pointer}
  main{padding:6px 18px 40px;display:grid;gap:16px;
    grid-template-columns:repeat(auto-fill,minmax(320px,1fr));align-items:start}
  .card{background:var(--panel);border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow);
    overflow:hidden;display:flex;flex-direction:column}
  .card .hd{padding:14px 15px 12px;border-bottom:1px solid var(--line)}
  .card .top{display:flex;align-items:center;gap:8px}
  .grp{font-size:11px;color:var(--accent);background:var(--accent-soft);padding:2px 8px;border-radius:999px;font-weight:600}
  .cname{font-size:16px;font-weight:700;margin:0}
  .path{font-size:11.5px;color:var(--muted);margin-top:4px;word-break:break-all;line-height:1.4}
  .open{display:inline-flex;align-items:center;gap:5px;margin-top:10px;font-size:12.5px;font-weight:600;
    color:var(--accent);text-decoration:none;background:var(--accent-soft);padding:6px 10px;border-radius:8px}
  .open svg{width:14px;height:14px;fill:var(--accent)}
  .cnt{color:var(--muted);font-size:12px;font-weight:500;margin-left:auto}
  ul{list-style:none;margin:0;padding:6px 8px 10px;overflow:auto;max-height:340px}
  li a{display:flex;align-items:center;gap:9px;padding:7px 8px;border-radius:9px;text-decoration:none;
    color:var(--text);font-size:13.5px}
  li a:hover{background:var(--chip)}
  li .ic{width:16px;height:16px;flex:none}
  li .nm{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  li .mt{color:var(--muted);font-size:11.5px;flex:none;font-variant-numeric:tabular-nums}
  .empty{color:var(--muted);font-size:13px;padding:18px;text-align:center}
  .foot{color:var(--muted);font-size:11.5px;text-align:center;padding:0 0 26px}
  @media(max-width:640px){
    main{grid-template-columns:1fr;padding:6px 12px 36px}
    header{padding:16px 14px 10px}
    .search{min-width:0;flex:1}
    ul{max-height:none}
  }
</style>
</head>
<body data-theme="light">
<header>
  <div>
    <h1>文件夹入口工作台</h1>
    <div class="sub">一屏直达高频文件夹 · 生成于 __GEN__</div>
  </div>
  <div class="spacer"></div>
  <label class="search">
    <svg viewBox="0 0 24 24"><path d="M15.5 14h-.79l-.28-.27a6.5 6.5 0 1 0-.7.7l.27.28v.79l5 5 1.5-1.5-5-5zm-6 0A4.5 4.5 0 1 1 14 9.5 4.5 4.5 0 0 1 9.5 14z"/></svg>
    <input id="q" placeholder="筛选入口 / 文件…" autocomplete="off">
  </label>
  <button class="iconbtn" id="theme">深色</button>
</header>
<main id="cards"></main>
<div class="foot">本地单文件 · 运行时零本机 IO · 改 entries.json 后重跑 <code>python generate_launcher.py</code> 刷新</div>
<script>
const DATA = __DATA__;
const FOLDER_SVG = '<svg class="ic" viewBox="0 0 24 24" fill="var(--folder)"><path d="M10 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-8l-2-2z"/></svg>';
const FILE_SVG = '<svg class="ic" viewBox="0 0 24 24" fill="var(--file)"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8l-6-6zm0 2 4 4h-4V4z"/></svg>';
const OPEN_SVG = '<svg viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7h-2v7zM14 3v2h3.59l-9.3 9.29 1.42 1.42L19 6.41V10h2V3h-7z"/></svg>';
function esc(s){return (s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));}
function card(e){
  const d=document.createElement('div'); d.className='card';
  const grp = e.group ? '<span class="grp">'+esc(e.group)+'</span>' : '';
  let items='';
  if(!e.children.length){ items='<div class="empty">（空 / 无访问权限）</div>'; }
  else { items='<ul>'+e.children.map(c=>
    '<li><a href="'+esc(c.link)+'" target="_blank" rel="noopener">'+
    (c.is_dir?FOLDER_SVG:FILE_SVG)+
    '<span class="nm">'+esc(c.name)+'</span>'+
    '<span class="mt">'+esc(c.mtime)+'</span></a></li>').join('')+'</ul>'; }
  d.innerHTML =
    '<div class="hd"><div class="top">'+grp+'<p class="cname">'+esc(e.name)+'</p>'+
    '<span class="cnt">'+e.count+' 项</span></div>'+
    '<div class="path">'+esc(e.path)+'</div>'+
    '<a class="open" href="'+esc(e.link)+'" target="_blank" rel="noopener">'+OPEN_SVG+'打开</a></div>'+
    items;
  return d;
}
function render(f){
  f=(f||'').toLowerCase();
  const wrap=document.getElementById('cards'); wrap.innerHTML='';
  let shown=0;
  DATA.forEach(e=>{
    const hitEntry = !f || e.name.toLowerCase().includes(f) || (e.group||'').toLowerCase().includes(f);
    const kids = f ? e.children.filter(c=>c.name.toLowerCase().includes(f)) : e.children;
    if(!hitEntry && !kids.length) return;
    const ce=Object.assign({},e, {children: hitEntry?e.children:kids});
    wrap.appendChild(card(ce)); shown++;
  });
  if(!shown) wrap.innerHTML='<div class="empty">没有匹配的入口或文件</div>';
}
document.getElementById('q').addEventListener('input',ev=>render(ev.target.value));
const tb=document.getElementById('theme');
const saved=localStorage.getItem('fl_theme'); if(saved) document.body.setAttribute('data-theme',saved);
function sync(){tb.textContent=document.body.getAttribute('data-theme')==='dark'?'浅色':'深色';}
sync();
tb.addEventListener('click',()=>{const cur=document.body.getAttribute('data-theme');
  const nx=cur==='dark'?'light':'dark';document.body.setAttribute('data-theme',nx);
  localStorage.setItem('fl_theme',nx);sync();});
render('');
</script>
</body>
</html>
"""


def main():
    with open(ENTRIES, encoding="utf-8") as f:
        cfg = json.load(f)
    vault_root = cfg.get("vault_root", "")
    cfg_name = cfg.get("vault_name", "")
    vault_id = find_vault_id(vault_root)
    if vault_id:
        print("(info) Obsidian vault ID:", vault_id, "<-", vault_root)
    else:
        vault_id = cfg_name
        if cfg_name:
            print("(warn) 未在 Obsidian 注册表找到", vault_root,
                  "，回退用名称", repr(cfg_name), "— 可能仍报 Vault not found")
    entries = [scan(e, vault_root, vault_id) for e in cfg.get("entries", [])]
    generated = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    html = render(entries, generated)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK ->", OUT, "| entries:", len(entries),
          "| children:", sum(e["count"] for e in entries))


if __name__ == "__main__":
    main()
