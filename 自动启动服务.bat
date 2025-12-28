@echo off
chcp 65001 >nul
title AussieStage AI - 自动启动服务
color 0A
echo ========================================
echo   AussieStage AI - 自动启动服务
echo ========================================
echo.

REM 获取脚本所在目录
cd /d "%~dp0"

REM 设置变量
set BACKEND_PORT=8000
set FRONTEND_PORT=3000
set NODE_PATH=C:\Program Files\nodejs\node.exe
set NPM_PATH=C:\Program Files\nodejs\npm.cmd

REM 检查 Node.js 路径
if not exist "%NODE_PATH%" (
    echo [警告] 未找到 Node.js，尝试使用系统 PATH...
    where node >nul 2>&1
    if errorlevel 1 (
        echo [错误] 未找到 Node.js，请先安装 Node.js
        pause
        exit /b 1
    )
    set NODE_PATH=node
    set NPM_PATH=npm
)

echo [1/6] 检查环境配置...
echo ----------------------------------------
if not exist ".env" (
    echo [信息] .env 文件不存在，正在创建...
    (
        echo # AussieStage AI 环境配置
        echo # 请填写您的实际 API Token
        echo.
        echo # Replicate API Token (必需)
        echo REPLICATE_API_TOKEN=your_replicate_api_token_here
        echo.
        echo # OpenAI API Key (可选)
        echo OPENAI_API_KEY=your_openai_api_key_here
        echo.
        echo # Supabase 配置 (可选)
        echo SUPABASE_URL=your_supabase_url_here
        echo SUPABASE_KEY=your_supabase_key_here
    ) > .env
    echo [√] .env 文件已创建
) else (
    echo [√] .env 文件存在
)
echo.

echo [2/6] 检查后端环境...
echo ----------------------------------------
cd backend
if not exist "venv" (
    echo [信息] 虚拟环境不存在，正在创建...
    python -m venv venv
    if errorlevel 1 (
        echo [错误] 虚拟环境创建失败
        cd ..
        pause
        exit /b 1
    )
    echo [√] 虚拟环境已创建
) else (
    echo [√] 虚拟环境存在
)

call venv\Scripts\activate.bat
pip show fastapi >nul 2>&1
if errorlevel 1 (
    echo [信息] 正在安装后端依赖...
    pip install -q -r ..\requirements.txt
    if errorlevel 1 (
        echo [错误] 依赖安装失败
        cd ..
        pause
        exit /b 1
    )
    echo [√] 依赖已安装
) else (
    echo [√] 依赖已安装
)
cd ..
echo.

echo [3/6] 检查前端环境...
echo ----------------------------------------
cd frontend
if not exist "node_modules" (
    echo [信息] 正在安装前端依赖...
    call "%NPM_PATH%" install
    if errorlevel 1 (
        echo [错误] 依赖安装失败
        cd ..
        pause
        exit /b 1
    )
    echo [√] 依赖已安装
) else (
    echo [√] 依赖已安装
)
cd ..
echo.

echo [4/6] 检查现有服务...
echo ----------------------------------------
netstat -ano | findstr ":%BACKEND_PORT%" >nul
if %errorlevel% == 0 (
    echo [信息] 后端端口 %BACKEND_PORT% 已被占用
    echo [信息] 正在停止现有后端服务...
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":%BACKEND_PORT%" ^| findstr "LISTENING"') do (
        taskkill /F /PID %%a >nul 2>&1
    )
    timeout /t 2 /nobreak >nul
    echo [√] 已停止现有后端服务
) else (
    echo [√] 后端端口 %BACKEND_PORT% 未被占用
)

netstat -ano | findstr ":%FRONTEND_PORT%" >nul
if %errorlevel% == 0 (
    echo [信息] 前端端口 %FRONTEND_PORT% 已被占用
    echo [信息] 正在停止现有前端服务...
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":%FRONTEND_PORT%" ^| findstr "LISTENING"') do (
        taskkill /F /PID %%a >nul 2>&1
    )
    timeout /t 2 /nobreak >nul
    echo [√] 已停止现有前端服务
) else (
    echo [√] 前端端口 %FRONTEND_PORT% 未被占用
)
echo.

echo [5/6] 启动后端服务...
echo ----------------------------------------
start "AussieStage AI - 后端服务 (端口 %BACKEND_PORT%)" cmd /k "cd /d %~dp0backend && venv\Scripts\activate.bat && python main.py"
timeout /t 3 /nobreak >nul
echo [√] 后端服务已启动
echo.

echo [6/6] 启动前端服务...
echo ----------------------------------------
start "AussieStage AI - 前端服务 (端口 %FRONTEND_PORT%)" cmd /k "cd /d %~dp0frontend && %NPM_PATH% run dev"
timeout /t 5 /nobreak >nul
echo [√] 前端服务已启动
echo.

echo ========================================
echo   服务启动完成！
echo ========================================
echo.
echo 后端服务: http://localhost:%BACKEND_PORT%
echo 后端文档: http://localhost:%BACKEND_PORT%/docs
echo 前端应用: http://localhost:%FRONTEND_PORT%
echo.
echo 两个服务窗口已打开，您可以：
echo - 查看服务日志
echo - 关闭窗口即可停止对应服务
echo.
echo 正在验证服务状态...
echo.

REM 等待服务启动
timeout /t 3 /nobreak >nul

REM 验证后端服务
echo 验证后端服务...
curl -s http://localhost:%BACKEND_PORT%/ >nul 2>&1
if %errorlevel% == 0 (
    echo [√] 后端服务运行正常
) else (
    echo [×] 后端服务可能还在启动中，请稍候...
)

REM 验证前端服务
echo 验证前端服务...
curl -s http://localhost:%FRONTEND_PORT%/ >nul 2>&1
if %errorlevel% == 0 (
    echo [√] 前端服务运行正常
) else (
    echo [×] 前端服务可能还在启动中，请稍候...
)

echo.
echo ========================================
echo 提示：如果服务无法访问，请：
echo 1. 检查服务窗口中的错误信息
echo 2. 等待 10-20 秒后刷新浏览器
echo 3. 运行 检查服务.bat 查看详细状态
echo ========================================
echo.
pause

