@echo off
chcp 65001 >nul
title AussieStage AI - 立即修复服务
color 0C
echo ========================================
echo   AussieStage AI - 立即修复服务
echo ========================================
echo.
echo 正在停止所有现有服务...
echo.

REM 获取脚本所在目录
cd /d "%~dp0"

set BACKEND_PORT=8000
set FRONTEND_PORT=3000

REM 停止所有后端进程
echo [1] 停止后端服务...
tasklist | findstr /i "python.exe" >nul
if %errorlevel% == 0 (
    echo     正在停止 Python 进程...
    taskkill /F /IM python.exe >nul 2>&1
    timeout /t 2 /nobreak >nul
    echo     [√] 后端进程已停止
) else (
    echo     [√] 没有运行中的后端进程
)

REM 停止所有前端进程
echo [2] 停止前端服务...
tasklist | findstr /i "node.exe" >nul
if %errorlevel% == 0 (
    echo     正在停止 Node.js 进程...
    taskkill /F /IM node.exe >nul 2>&1
    timeout /t 2 /nobreak >nul
    echo     [√] 前端进程已停止
) else (
    echo     [√] 没有运行中的前端进程
)

REM 确保端口释放
echo [3] 确保端口释放...
timeout /t 3 /nobreak >nul
netstat -ano | findstr ":%BACKEND_PORT%" >nul
if %errorlevel% == 0 (
    echo     [警告] 端口 %BACKEND_PORT% 仍被占用，强制释放...
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":%BACKEND_PORT%" ^| findstr "LISTENING"') do (
        taskkill /F /PID %%a >nul 2>&1
    )
    timeout /t 2 /nobreak >nul
)

netstat -ano | findstr ":%FRONTEND_PORT%" >nul
if %errorlevel% == 0 (
    echo     [警告] 端口 %FRONTEND_PORT% 仍被占用，强制释放...
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":%FRONTEND_PORT%" ^| findstr "LISTENING"') do (
        taskkill /F /PID %%a >nul 2>&1
    )
    timeout /t 2 /nobreak >nul
)
echo     [√] 端口已释放
echo.

echo [4] 启动后端服务...
echo ----------------------------------------
cd backend
if not exist "venv" (
    echo     正在创建虚拟环境...
    python -m venv venv
)
call venv\Scripts\activate.bat
pip show fastapi >nul 2>&1
if errorlevel 1 (
    echo     正在安装依赖...
    pip install -q -r ..\requirements.txt
)
start "AussieStage AI - 后端服务 (端口 %BACKEND_PORT%)" cmd /k "cd /d %~dp0backend && venv\Scripts\activate.bat && python main.py"
cd ..
timeout /t 5 /nobreak >nul
echo     [√] 后端服务已启动
echo.

echo [5] 启动前端服务...
echo ----------------------------------------
cd frontend
if not exist "node_modules" (
    echo     正在安装依赖...
    if exist "C:\Program Files\nodejs\npm.cmd" (
        call "C:\Program Files\nodejs\npm.cmd" install
    ) else (
        call npm install
    )
)
if exist "C:\Program Files\nodejs\npm.cmd" (
    start "AussieStage AI - 前端服务 (端口 %FRONTEND_PORT%)" cmd /k "cd /d %~dp0frontend && C:\Program Files\nodejs\npm.cmd run dev"
) else (
    start "AussieStage AI - 前端服务 (端口 %FRONTEND_PORT%)" cmd /k "cd /d %~dp0frontend && npm run dev"
)
cd ..
timeout /t 8 /nobreak >nul
echo     [√] 前端服务已启动
echo.

echo [6] 验证服务状态...
echo ----------------------------------------
timeout /t 5 /nobreak >nul

echo 测试后端服务...
curl -s http://localhost:%BACKEND_PORT%/ >nul 2>&1
if %errorlevel% == 0 (
    echo     [√] 后端服务运行正常: http://localhost:%BACKEND_PORT%
) else (
    echo     [×] 后端服务无法访问，请检查服务窗口中的错误信息
)

echo 测试前端服务...
curl -s http://localhost:%FRONTEND_PORT%/ >nul 2>&1
if %errorlevel% == 0 (
    echo     [√] 前端服务运行正常: http://localhost:%FRONTEND_PORT%
) else (
    echo     [×] 前端服务无法访问，请检查服务窗口中的错误信息
    echo     [提示] 前端服务可能需要更多时间启动，请等待 10-20 秒
)
echo.

echo ========================================
echo   修复完成！
echo ========================================
echo.
echo 服务访问地址：
echo   后端 API: http://localhost:%BACKEND_PORT%
echo   后端文档: http://localhost:%BACKEND_PORT%/docs
echo   前端应用: http://localhost:%FRONTEND_PORT%
echo.
echo 重要提示：
echo   1. 如果服务仍无法访问，请查看服务窗口中的错误信息
echo   2. 前端服务启动可能需要 10-30 秒，请耐心等待
echo   3. 如果问题持续，请检查防火墙设置
echo   4. 确保 .env 文件已正确配置
echo.
echo 两个服务窗口已打开，您可以：
echo   - 查看服务运行日志
echo   - 查看错误信息（如果有）
echo   - 关闭窗口即可停止对应服务
echo.
pause

