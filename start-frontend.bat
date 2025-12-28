@echo off
chcp 65001 >nul
echo ========================================
echo 启动前端服务
echo ========================================
echo.

cd /d "%~dp0frontend"

REM 检查 Node.js
if exist "C:\Program Files\nodejs\node.exe" (
    set NODE_PATH=C:\Program Files\nodejs\node.exe
    set NPM_PATH=C:\Program Files\nodejs\npm.cmd
) else (
    echo 错误: 未找到 Node.js
    echo 请确保 Node.js 已安装在 C:\Program Files\nodejs\
    pause
    exit /b 1
)

REM 检查依赖
if not exist "node_modules" (
    echo 正在安装前端依赖...
    call "%NPM_PATH%" install
    if errorlevel 1 (
        echo 依赖安装失败
        pause
        exit /b 1
    )
)

echo.
echo 启动前端开发服务器 (端口 3000)...
echo ========================================
echo.

REM 使用完整路径启动
call "%NPM_PATH%" run dev

pause

