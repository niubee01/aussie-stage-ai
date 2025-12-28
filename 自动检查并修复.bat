@echo off
chcp 65001 >nul
title AussieStage AI - 自动检查并修复
color 0B
echo ========================================
echo   AussieStage AI - 自动检查并修复
echo ========================================
echo.

REM 获取脚本所在目录
cd /d "%~dp0"

set BACKEND_PORT=8000
set FRONTEND_PORT=3000
set BACKEND_OK=0
set FRONTEND_OK=0

echo [检查] 正在检查服务状态...
echo.

REM 检查后端服务
echo [1] 检查后端服务 (端口 %BACKEND_PORT%)...
netstat -ano | findstr ":%BACKEND_PORT%" | findstr "LISTENING" >nul
if %errorlevel% == 0 (
    echo     [√] 端口已被占用
    curl -s http://localhost:%BACKEND_PORT%/ >nul 2>&1
    if %errorlevel% == 0 (
        echo     [√] 服务可访问
        set BACKEND_OK=1
    ) else (
        echo     [×] 端口被占用但服务无法访问
        echo     [修复] 正在重启后端服务...
        for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":%BACKEND_PORT%" ^| findstr "LISTENING"') do (
            taskkill /F /PID %%a >nul 2>&1
        )
        timeout /t 2 /nobreak >nul
        cd backend
        call venv\Scripts\activate.bat
        start "AussieStage AI - 后端服务" cmd /k "cd /d %~dp0backend && venv\Scripts\activate.bat && python main.py"
        cd ..
        timeout /t 3 /nobreak >nul
        echo     [√] 后端服务已重启
    )
) else (
    echo     [×] 端口未被占用，服务未运行
    echo     [修复] 正在启动后端服务...
    cd backend
    if not exist "venv" (
        python -m venv venv
    )
    call venv\Scripts\activate.bat
    pip show fastapi >nul 2>&1
    if errorlevel 1 (
        pip install -q -r ..\requirements.txt
    )
    start "AussieStage AI - 后端服务" cmd /k "cd /d %~dp0backend && venv\Scripts\activate.bat && python main.py"
    cd ..
    timeout /t 3 /nobreak >nul
    echo     [√] 后端服务已启动
    set BACKEND_OK=1
)
echo.

REM 检查前端服务
echo [2] 检查前端服务 (端口 %FRONTEND_PORT%)...
netstat -ano | findstr ":%FRONTEND_PORT%" | findstr "LISTENING" >nul
if %errorlevel% == 0 (
    echo     [√] 端口已被占用
    curl -s http://localhost:%FRONTEND_PORT%/ >nul 2>&1
    if %errorlevel% == 0 (
        echo     [√] 服务可访问
        set FRONTEND_OK=1
    ) else (
        echo     [×] 端口被占用但服务无法访问
        echo     [修复] 正在重启前端服务...
        for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":%FRONTEND_PORT%" ^| findstr "LISTENING"') do (
            taskkill /F /PID %%a >nul 2>&1
        )
        timeout /t 2 /nobreak >nul
        cd frontend
        if exist "C:\Program Files\nodejs\npm.cmd" (
            start "AussieStage AI - 前端服务" cmd /k "cd /d %~dp0frontend && C:\Program Files\nodejs\npm.cmd run dev"
        ) else (
            start "AussieStage AI - 前端服务" cmd /k "cd /d %~dp0frontend && npm run dev"
        )
        cd ..
        timeout /t 5 /nobreak >nul
        echo     [√] 前端服务已重启
    )
) else (
    echo     [×] 端口未被占用，服务未运行
    echo     [修复] 正在启动前端服务...
    cd frontend
    if not exist "node_modules" (
        if exist "C:\Program Files\nodejs\npm.cmd" (
            call "C:\Program Files\nodejs\npm.cmd" install
        ) else (
            call npm install
        )
    )
    if exist "C:\Program Files\nodejs\npm.cmd" (
        start "AussieStage AI - 前端服务" cmd /k "cd /d %~dp0frontend && C:\Program Files\nodejs\npm.cmd run dev"
    ) else (
        start "AussieStage AI - 前端服务" cmd /k "cd /d %~dp0frontend && npm run dev"
    )
    cd ..
    timeout /t 5 /nobreak >nul
    echo     [√] 前端服务已启动
    set FRONTEND_OK=1
)
echo.

REM 最终验证
echo [验证] 最终验证服务状态...
echo.
timeout /t 3 /nobreak >nul

curl -s http://localhost:%BACKEND_PORT%/ >nul 2>&1
if %errorlevel% == 0 (
    echo [√] 后端服务: http://localhost:%BACKEND_PORT% - 运行正常
) else (
    echo [×] 后端服务: http://localhost:%BACKEND_PORT% - 无法访问（可能还在启动中）
)

curl -s http://localhost:%FRONTEND_PORT%/ >nul 2>&1
if %errorlevel% == 0 (
    echo [√] 前端服务: http://localhost:%FRONTEND_PORT% - 运行正常
) else (
    echo [×] 前端服务: http://localhost:%FRONTEND_PORT% - 无法访问（可能还在启动中）
)

echo.
echo ========================================
if %BACKEND_OK%==1 if %FRONTEND_OK%==1 (
    echo   所有服务运行正常！
) else (
    echo   服务可能还在启动中，请稍候...
    echo   如果 30 秒后仍无法访问，请检查服务窗口中的错误信息
)
echo ========================================
echo.
echo 访问地址：
echo   后端文档: http://localhost:%BACKEND_PORT%/docs
echo   前端应用: http://localhost:%FRONTEND_PORT%
echo.
pause

