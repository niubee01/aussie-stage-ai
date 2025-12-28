@echo off
chcp 65001 >nul
title AussieStage AI - 启动前端服务
color 0E
echo ========================================
echo   启动前端服务 (端口 3000)
echo ========================================
echo.

cd /d "%~dp0frontend"

REM 检查 Node.js
if exist "C:\Program Files\nodejs\npm.cmd" (
    set NPM_PATH=C:\Program Files\nodejs\npm.cmd
) else (
    where npm >nul 2>&1
    if errorlevel 1 (
        echo [错误] 未找到 Node.js
        echo 请确保 Node.js 已安装
        pause
        exit /b 1
    )
    set NPM_PATH=npm
)

REM 检查依赖
if not exist "node_modules" (
    echo [信息] 正在安装前端依赖...
    call "%NPM_PATH%" install
    if errorlevel 1 (
        echo [错误] 依赖安装失败
        pause
        exit /b 1
    )
)

echo.
echo [信息] 正在启动前端开发服务器...
echo [信息] 服务将在 http://localhost:3000 启动
echo.
echo 提示：前端服务启动可能需要 10-30 秒
echo 请等待看到 "Ready" 或 "Local: http://localhost:3000" 消息
echo.
echo ========================================
echo.

REM 启动服务
call "%NPM_PATH%" run dev

pause

