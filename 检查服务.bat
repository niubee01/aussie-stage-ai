@echo off
chcp 65001 >nul
echo ========================================
echo 检查 AussieStage AI 服务状态
echo ========================================
echo.

echo [1] 检查端口占用情况
echo ----------------------------------------
echo 检查端口 8000 (后端)...
netstat -ano | findstr ":8000" >nul
if %errorlevel% == 0 (
    echo [√] 端口 8000 已被占用 (后端服务可能正在运行)
    netstat -ano | findstr ":8000"
) else (
    echo [×] 端口 8000 未被占用 (后端服务未运行)
)
echo.

echo 检查端口 3000 (前端)...
netstat -ano | findstr ":3000" >nul
if %errorlevel% == 0 (
    echo [√] 端口 3000 已被占用 (前端服务可能正在运行)
    netstat -ano | findstr ":3000"
) else (
    echo [×] 端口 3000 未被占用 (前端服务未运行)
)
echo.

echo [2] 检查进程
echo ----------------------------------------
echo 检查 Python 进程 (后端)...
tasklist | findstr /i "python.exe" >nul
if %errorlevel% == 0 (
    echo [√] 发现 Python 进程
    tasklist | findstr /i "python.exe"
) else (
    echo [×] 未发现 Python 进程
)
echo.

echo 检查 Node.js 进程 (前端)...
tasklist | findstr /i "node.exe" >nul
if %errorlevel% == 0 (
    echo [√] 发现 Node.js 进程
    tasklist | findstr /i "node.exe"
) else (
    echo [×] 未发现 Node.js 进程
)
echo.

echo [3] 测试服务连接
echo ----------------------------------------
echo 测试后端服务 (http://localhost:8000)...
curl -s http://localhost:8000/ >nul 2>&1
if %errorlevel% == 0 (
    echo [√] 后端服务可访问
    curl -s http://localhost:8000/
) else (
    echo [×] 后端服务无法访问
)
echo.

echo 测试前端服务 (http://localhost:3000)...
curl -s http://localhost:3000/ >nul 2>&1
if %errorlevel% == 0 (
    echo [√] 前端服务可访问
) else (
    echo [×] 前端服务无法访问
)
echo.

echo [4] 检查环境配置
echo ----------------------------------------
if exist ".env" (
    echo [√] .env 文件存在
) else (
    echo [×] .env 文件不存在
)
echo.

if exist "backend\venv" (
    echo [√] 后端虚拟环境存在
) else (
    echo [×] 后端虚拟环境不存在
)
echo.

if exist "frontend\node_modules" (
    echo [√] 前端依赖已安装
) else (
    echo [×] 前端依赖未安装
)
echo.

echo ========================================
echo 检查完成
echo ========================================
echo.
echo 提示：
echo - 如果端口被占用但无法访问，可能是服务启动失败
echo - 如果端口未被占用，需要启动服务
echo - 可以在浏览器中访问以下地址验证：
echo   后端: http://localhost:8000/docs
echo   前端: http://localhost:3000
echo.
pause

