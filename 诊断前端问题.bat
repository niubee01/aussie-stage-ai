@echo off
chcp 65001 >nul
title 诊断前端问题
color 0E
echo ========================================
echo   诊断前端启动问题
echo ========================================
echo.

cd /d "%~dp0frontend"

echo [1] 检查 Node.js...
echo ----------------------------------------
if exist "C:\Program Files\nodejs\node.exe" (
    "C:\Program Files\nodejs\node.exe" --version
    echo [√] Node.js 已找到
) else (
    where node >nul 2>&1
    if errorlevel 1 (
        echo [×] 未找到 Node.js
        pause
        exit /b 1
    ) else (
        node --version
        echo [√] Node.js 已找到
    )
)
echo.

echo [2] 检查依赖...
echo ----------------------------------------
if exist "node_modules" (
    echo [√] node_modules 存在
) else (
    echo [×] node_modules 不存在
    echo [修复] 正在安装依赖...
    if exist "C:\Program Files\nodejs\npm.cmd" (
        call "C:\Program Files\nodejs\npm.cmd" install
    ) else (
        call npm install
    )
)
echo.

echo [3] 检查 Next.js...
echo ----------------------------------------
if exist "node_modules\next" (
    echo [√] Next.js 已安装
) else (
    echo [×] Next.js 未安装
    echo [修复] 正在安装 Next.js...
    if exist "C:\Program Files\nodejs\npm.cmd" (
        call "C:\Program Files\nodejs\npm.cmd" install next
    ) else (
        call npm install next
    )
)
echo.

echo [4] 检查 TypeScript 配置...
echo ----------------------------------------
if exist "tsconfig.json" (
    echo [√] tsconfig.json 存在
) else (
    echo [×] tsconfig.json 不存在
)
echo.

echo [5] 尝试启动前端服务（查看错误信息）...
echo ----------------------------------------
echo 正在启动，请查看下面的错误信息...
echo.
if exist "C:\Program Files\nodejs\npm.cmd" (
    call "C:\Program Files\nodejs\npm.cmd" run dev
) else (
    call npm run dev
)

pause

