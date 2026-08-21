@echo off
cd /d "%~dp0"
REM 解耦版隔离启动器：强制占用 8766，避免与旧版 8765 撞车
set WB_PORT=8766
set WB_DATA_DIR=%~dp0decouple_data
REM 优先使用 PATH 中的 python（可移植，兼容他人机器）；找不到则提示
where python >nul 2>&1
if %errorlevel%==0 (
    python serve.py
) else (
    echo 未找到 python，请先安装 Python 3 并加入 PATH 后再运行本启动器。
    pause
    exit /b 1
)
pause
