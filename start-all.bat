@echo off
chcp 65001 >nul
echo ========================================
echo 启动 AussieStage AI 应用
echo ========================================
echo.

REM 获取脚本所在目录
cd /d "%~dp0"

REM 检查 .env 文件
if not exist ".env" (
    echo 警告: .env 文件不存在，正在创建示例文件...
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
    echo .env 文件已创建，请编辑并填入您的 API Token
    echo.
)

REM 检查 Python
echo 检查 Python 环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到 Python，请先安装 Python
    pause
    exit /b 1
)

REM 检查 Node.js
echo 检查 Node.js 环境...
if exist "C:\Program Files\nodejs\node.exe" (
    set NODE_PATH=C:\Program Files\nodejs\node.exe
    set NPM_PATH=C:\Program Files\nodejs\npm.cmd
    "%NODE_PATH%" --version >nul 2>&1
    if errorlevel 1 (
        echo 错误: Node.js 无法运行
        pause
        exit /b 1
    )
) else (
    node --version >nul 2>&1
    if errorlevel 1 (
        echo 错误: 未找到 Node.js，请先安装 Node.js
        pause
        exit /b 1
    )
    set NODE_PATH=node
    set NPM_PATH=npm
)

REM 检查后端虚拟环境
echo.
echo 检查后端依赖...
cd backend
if not exist "venv" (
    echo 未找到虚拟环境，正在创建...
    python -m venv venv
)

REM 激活虚拟环境并安装依赖
echo 激活虚拟环境并检查依赖...
call venv\Scripts\activate.bat
pip install -q -r ..\requirements.txt
cd ..

REM 检查前端依赖
echo 检查前端依赖...
cd frontend
if not exist "node_modules" (
    echo 未找到 node_modules，正在安装依赖...
    call "%NPM_PATH%" install
)
cd ..

REM 启动后端服务
echo.
echo ========================================
echo 启动后端服务 (端口 8000)...
echo ========================================
start "AussieStage AI - 后端服务" cmd /k "cd backend && venv\Scripts\activate.bat && python main.py"

REM 等待后端启动
timeout /t 3 /nobreak >nul

REM 启动前端服务
echo 启动前端服务 (端口 3000)...
echo ========================================
start "AussieStage AI - 前端服务" cmd /k "cd /d %~dp0frontend && %NPM_PATH% run dev"

REM 等待前端启动
timeout /t 5 /nobreak >nul

echo.
echo ========================================
echo 服务启动完成！
echo ========================================
echo 后端 API: http://localhost:8000
echo 后端文档: http://localhost:8000/docs
echo 前端应用: http://localhost:3000
echo.
echo 两个服务窗口已打开，关闭窗口即可停止服务
echo ========================================
echo.
pause

