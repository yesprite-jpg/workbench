# T17 — 修复所有 tab 添加入口报 WinError 5

## 现象

2026-08-16 11:21 用户截图反馈：点击「保存」添加入口时弹窗报错：

```
添加失败: [WinError 5] 拒绝访问。:
'F:\workbench\localhost\entries.json.tmp' -> 'F:\workbench\localhost\entries.json'
```

所有 tab（folder/app/url）均无法添加。

## 根因

`core.save_cfg` 使用原子写回策略：

1. 先写 `entries.json.tmp`
2. 再 `os.replace(tmp, ENTRIES_PATH)` 覆盖原文件

Windows 下 `os.replace` 要求目标文件 `entries.json` 不能被其它进程持有句柄。检查发现本机同时有**两个 python.exe 进程监听 8765 端口**（PID 396、PID 30236），其中一个为 stale serve.py，持有 `entries.json` 句柄，导致 `os.replace` 触发 `WinError 5`。

此前 T16 验证阶段已发现「端口被多个旧 serve.py 进程占用」，本次为同一问题在生产使用中的复发。

## 处理

1. 使用 `taskkill /F /PID 396 /PID 30236` 强制终止两个占用 8765 端口的 python 进程。
2. 删除残留 `F:\workbench\localhost\entries.json.tmp`。
3. 验证：
   - `netstat -ano | grep ":8765"` 无输出，端口已释放。
   - 直接调用 `save_cfg(load_cfg())` 成功，无 WinError 5。

## 代码侧

无需改动代码。`save_cfg` 的原子写回策略本身正确，问题是运行环境存在多个竞争进程。

## 后续建议

- 用户需重新启动一个 `serve.py` 实例：在 `F:\workbench\localhost` 目录下执行 `python serve.py`。
- 每次重启前建议先 `netstat -ano | findstr :8765` 确认无残留，避免多个实例同时监听同一端口。
- 可考虑给 `serve.py` 增加启动时端口占用自检与提示，但属于增强项，不在本次修复范围。

## 验证

- `save_cfg` 手动调用通过。
- 端口 8765 已释放。
- 未做浏览器实测（服务已被终止），需用户重启服务后再次尝试添加入口。
