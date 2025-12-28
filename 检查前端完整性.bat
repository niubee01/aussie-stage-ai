@echo off
chcp 65001 >nul
title 检查前端完整性
color 0E
echo ========================================
echo   检查前端项目完整性
echo ========================================
echo.

cd /d "%~dp0frontend"

echo [1] 检查必要文件...
echo ----------------------------------------
set MISSING=0

if exist "package.json" (
    echo [√] package.json
) else (
    echo [×] package.json - 缺失！
    set MISSING=1
)

if exist "tsconfig.json" (
    echo [√] tsconfig.json
) else (
    echo [×] tsconfig.json - 缺失！
    set MISSING=1
)

if exist "next.config.js" (
    echo [√] next.config.js
) else (
    echo [×] next.config.js - 缺失！
    set MISSING=1
)

if exist "postcss.config.js" (
    echo [√] postcss.config.js
) else (
    echo [×] postcss.config.js - 缺失！
    set MISSING=1
)

if exist "tailwind.config.js" (
    echo [√] tailwind.config.js
) else (
    echo [×] tailwind.config.js - 缺失！
    set MISSING=1
)

if exist "app\layout.tsx" (
    echo [√] app\layout.tsx
) else (
    echo [×] app\layout.tsx - 缺失！
    set MISSING=1
)

if exist "app\page.tsx" (
    echo [√] app\page.tsx
) else (
    echo [×] app\page.tsx - 缺失！
    set MISSING=1
)

if exist "app\globals.css" (
    echo [√] app\globals.css
) else (
    echo [×] app\globals.css - 缺失！
    set MISSING=1
)

echo.
echo [2] 检查依赖...
echo ----------------------------------------
if exist "node_modules" (
    echo [√] node_modules 目录存在
    
    if exist "node_modules\next" (
        echo [√] Next.js 已安装
    ) else (
        echo [×] Next.js 未安装！
        set MISSING=1
    )
    
    if exist "node_modules\react" (
        echo [√] React 已安装
    ) else (
        echo [×] React 未安装！
        set MISSING=1
    )
    
    if exist "node_modules\typescript" (
        echo [√] TypeScript 已安装
    ) else (
        echo [×] TypeScript 未安装！
        set MISSING=1
    )
) else (
    echo [×] node_modules 目录不存在！
    set MISSING=1
)

echo.
echo [3] 检查 Node.js 环境...
echo ----------------------------------------
if exist "C:\Program Files\nodejs\node.exe" (
    "C:\Program Files\nodejs\node.exe" --version
    echo [√] Node.js 已找到
) else (
    where node >nul 2>&1
    if errorlevel 1 (
        echo [×] Node.js 未找到！
        set MISSING=1
    ) else (
        node --version
        echo [√] Node.js 已找到
    )
)

echo.
echo [4] 检查端口占用...
echo ----------------------------------------
netstat -ano | findstr ":3000" >nul
if %errorlevel% == 0 (
    echo [×] 端口 3000 已被占用
    netstat -ano | findstr ":3000"
) else (
    echo [√] 端口 3000 未被占用
)

echo.
echo [5] 检查进程...
echo ----------------------------------------
tasklist | findstr /i "node.exe" >nul
if %errorlevel% == 0 (
    echo [×] 有 Node.js 进程在运行
    tasklist | findstr /i "node.exe"
) else (
    echo [√] 没有 Node.js 进程在运行
)

echo.
echo ========================================
if %MISSING% == 1 (
    echo   检查完成 - 发现问题！
    echo ========================================
    echo.
    echo 建议操作：
    echo 1. 如果缺少文件，请检查项目完整性
    echo 2. 如果缺少依赖，运行: npm install
    echo 3. 如果端口被占用，停止占用端口的进程
) else (
    echo   检查完成 - 所有必要文件都存在
    echo ========================================
    echo.
    echo 如果前端仍无法启动，可能是：
    echo 1. 代码编译错误
    echo 2. 运行时错误
    echo 3. 配置问题
    echo.
    echo 建议运行 "强制启动前端.bat" 查看详细错误信息
)
echo.
pause

