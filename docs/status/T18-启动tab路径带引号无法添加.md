# T18 — 启动 tab 添加软件入口因路径带引号失败

## 现象

2026-08-16 11:43 用户截图反馈：在启动 tab 点击「添加软件」，填写：

- 名称：`pureref`
- 启动路径：`"D:\PureRef\PureRef.exe"`
- 分组：`工具`

点击保存后报错：

```
添加失败：该软件路径不存在（v1 仅支持本地文件）
```

## 根因

用户从某处复制路径时带上了首尾双引号。`core.add_entry` 对 `app` 类型仅做了 `.strip()` 去空白，未剥离引号，导致 `os.path.isfile('"D:\\PureRef\\PureRef.exe"')` 判定为不存在。

实测 `D:\PureRef\PureRef.exe` 文件真实存在，且 `add_entry` 对 `folder` / `url` 同样未处理引号，存在同类隐患。

## 处理

在 `localhost/modules/core.py` 中新增 `_strip_quotes` 辅助函数：

```python
def _strip_quotes(s):
    s = (s or "").strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in ('"', "'"):
        s = s[1:-1].strip()
    return s
```

并在以下入口统一使用：

- `add_entry`：folder 的 `path`、app/url 的 `target`
- `update_entry`：old_key、folder 的 `path`、app/url 的 `target`
- `delete_entry`：key
- `delete_entries`：keys 列表

同时统一 `add_entry` 中 app 路径处理：由 `os.path.normpath` 改为 `os.path.abspath`，与 `update_entry` 保持一致，避免相对路径存储不一致。

## 验证

Python 单测：

```python
add_entry('app', {'name': 'pureref-test', 'target': '"D:\\PureRef\\PureRef.exe"', 'group': '工具'})
# -> True, None
add_entry('folder', {'name': 'pureref-dir-test', 'path': '"D:\\PureRef"', 'group': '工具'})
# -> True, None
```

两条记录均成功添加，落盘时自动去掉引号，路径保持为 `D:\PureRef\PureRef.exe` 与 `D:\PureRef`。测试后已清理临时条目。

## 注意事项

- 修改了 `core.py`，已运行的 `serve.py` 进程需重启才能加载新逻辑。
- 未做浏览器实测，重启服务后请在前端再用带引号的路径试一次。
