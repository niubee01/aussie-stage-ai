@echo off
chcp 65001 >nul
title 强制启动前端服务
color 0A
echo ========================================
echo   强制启动前端服务
echo ========================================
echo.

cd /d "%~dp0frontend"

REM 停止所有 Node.js 进程
echo [1] 清理现有进程...
taskkill /F /IM node.exe >nul 2>&1
timeout /t 2 /nobreak >nul
echo [√] 已清理
echo.

REM 检查 Node.js
echo [2] 检查环境...
if exist "C:\Program Files\nodejs\npm.cmd" (
    set NPM_CMD=C:\Program Files\nodejs\npm.cmd
    set NODE_CMD=C:\Program Files\nodejs\node.exe
) else (
    set NPM_CMD=npm
    set NODE_CMD=node
)

"%NODE_CMD%" --version >nul 2>&1
if errorlevel 1 (
    echo [×] Node.js 未找到
    pause
    exit /b 1
)
echo [√] Node.js 环境正常
echo.

REM 检查并安装依赖
echo [3] 检查依赖...
if not exist "node_modules\next" (
    echo [信息] 正在安装依赖（这可能需要几分钟）...
    call "%NPM_CMD%" install
    if errorlevel 1 (
        echo [×] 依赖安装失败
        pause
        exit /b 1
    )
)
echo [√] 依赖已就绪
echo.

REM 清理 Next.js 缓存
echo [4] 清理缓存...
if exist ".next" (
    rmdir /s /q .next >nul 2>&1
    echo [√] 已清理 .next 缓存
) else (
    echo [√] 无需清理
)
echo.

REM 设置环境变量
set NODE_ENV=development
set PORT=3000

echo [5] 启动前端服务...
echo ========================================
echo 服务将在 http://localhost:3000 启动
echo 请等待编译完成（首次启动可能需要 1-2 分钟）
echo.
echo 如果看到错误信息，请记录并告诉我
echo ========================================
echo.

REM 启动服务（显示所有输出）
call "%NPM_CMD%" run dev

pause

