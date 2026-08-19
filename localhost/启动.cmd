@echo off
cd /d "%~dp0"
REM 解耦版隔离启动器：强制占用 8766，避免与 main 旧版 8765 撞车
set WB_PORT=8766
set WB_DATA_DIR=%~dp0decouple_data
"C:\Users\Dell\.workbuddy\binaries\python\versions\3.13.12\python.exe" serve.py
pause
