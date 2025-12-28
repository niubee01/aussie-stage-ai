@echo off
chcp 65001 >nul
title 完整诊断前端问题
color 0C
echo ========================================
echo   完整诊断前端启动问题
echo ========================================
echo.

cd /d "%~dp0frontend"

echo [步骤 1] 检查所有必要文件...
echo ----------------------------------------
set ERRORS=0

if exist "package.json" (echo [√] package.json) else (echo [×] package.json 缺失! & set ERRORS=1)
if exist "tsconfig.json" (echo [√] tsconfig.json) else (echo [×] tsconfig.json 缺失! & set ERRORS=1)
if exist "next.config.js" (echo [√] next.config.js) else (echo [×] next.config.js 缺失! & set ERRORS=1)
if exist "postcss.config.js" (echo [√] postcss.config.js) else (echo [×] postcss.config.js 缺失! & set ERRORS=1)
if exist "tailwind.config.js" (echo [√] tailwind.config.js) else (echo [×] tailwind.config.js 缺失! & set ERRORS=1)
if exist "app\layout.tsx" (echo [√] app\layout.tsx) else (echo [×] app\layout.tsx 缺失! & set ERRORS=1)
if exist "app\page.tsx" (echo [√] app\page.tsx) else (echo [×] app\page.tsx 缺失! & set ERRORS=1)
if exist "app\globals.css" (echo [√] app\globals.css) else (echo [×] app\globals.css 缺失! & set ERRORS=1)
if exist "public" (echo [√] public 目录) else (echo [×] public 目录缺失! & set ERRORS=1)

echo.
echo [步骤 2] 检查依赖安装...
echo ----------------------------------------
if exist "node_modules" (
    echo [√] node_modules 存在
    if exist "node_modules\next" (echo [√] Next.js) else (echo [×] Next.js 未安装! & set ERRORS=1)
    if exist "node_modules\react" (echo [√] React) else (echo [×] React 未安装! & set ERRORS=1)
    if exist "node_modules\react-dom" (echo [√] React-DOM) else (echo [×] React-DOM 未安装! & set ERRORS=1)
    if exist "node_modules\typescript" (echo [√] TypeScript) else (echo [×] TypeScript 未安装! & set ERRORS=1)
    if exist "node_modules\.bin\next.cmd" (echo [√] Next.js CLI) else (echo [×] Next.js CLI 未找到! & set ERRORS=1)
) else (
    echo [×] node_modules 不存在!
    set ERRORS=1
)

echo.
echo [步骤 3] 检查 Node.js 环境...
echo ----------------------------------------
if exist "C:\Program Files\nodejs\node.exe" (
    "C:\Program Files\nodejs\node.exe" --version
    echo [√] Node.js 已找到
    set NODE_CMD=C:\Program Files\nodejs\node.exe
    set NPM_CMD=C:\Program Files\nodejs\npm.cmd
) else (
    where node >nul 2>&1
    if errorlevel 1 (
        echo [×] Node.js 未找到!
        set ERRORS=1
    ) else (
        node --version
        echo [√] Node.js 已找到
        set NODE_CMD=node
        set NPM_CMD=npm
    )
)

echo.
echo [步骤 4] 清理并准备启动...
echo ----------------------------------------
echo 停止所有 Node.js 进程...
taskkill /F /IM node.exe >nul 2>&1
timeout /t 2 /nobreak >nul

echo 清理 Next.js 缓存...
if exist ".next" (
    rmdir /s /q .next >nul 2>&1
    echo [√] 已清理 .next 缓存
) else (
    echo [√] 无需清理
)

echo.
echo [步骤 5] 尝试启动并显示详细输出...
echo ========================================
echo 正在启动前端服务...
echo 请仔细查看下面的输出，特别是错误信息！
echo ========================================
echo.

REM 设置环境变量
set NODE_ENV=development
set PORT=3000

REM 尝试启动
if defined NPM_CMD (
    call "%NPM_CMD%" run dev
) else (
    echo [错误] 无法找到 npm 命令
    pause
    exit /b 1
)

pause

