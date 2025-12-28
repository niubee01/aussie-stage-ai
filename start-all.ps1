# 启动前端和后端服务的 PowerShell 脚本

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "启动 AussieStage AI 应用" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# 获取脚本所在目录
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

# 检查 .env 文件
if (-not (Test-Path ".env")) {
    Write-Host "警告: .env 文件不存在，正在创建示例文件..." -ForegroundColor Yellow
    @"
# AussieStage AI 环境配置
# 请填写您的实际 API Token

# Replicate API Token (必需)
REPLICATE_API_TOKEN=your_replicate_api_token_here

# OpenAI API Key (可选)
OPENAI_API_KEY=your_openai_api_key_here

# Supabase 配置 (可选)
SUPABASE_URL=your_supabase_url_here
SUPABASE_KEY=your_supabase_key_here
"@ | Out-File -FilePath ".env" -Encoding UTF8
    Write-Host ".env 文件已创建，请编辑并填入您的 API Token" -ForegroundColor Yellow
}

# 检查 Python 环境
Write-Host "`n检查 Python 环境..." -ForegroundColor Green
$pythonCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $pythonCmd) {
    Write-Host "错误: 未找到 Python，请先安装 Python" -ForegroundColor Red
    exit 1
}
Write-Host "Python 版本: $($pythonCmd.Version)" -ForegroundColor Green

# 检查 Node.js 环境
Write-Host "检查 Node.js 环境..." -ForegroundColor Green
$nodeCmd = Get-Command node -ErrorAction SilentlyContinue
if (-not $nodeCmd) {
    Write-Host "错误: 未找到 Node.js，请先安装 Node.js" -ForegroundColor Red
    exit 1
}
Write-Host "Node.js 版本: $($nodeCmd.Version)" -ForegroundColor Green

# 检查后端依赖
Write-Host "`n检查后端依赖..." -ForegroundColor Green
$backendDir = Join-Path $scriptDir "backend"
if (-not (Test-Path (Join-Path $backendDir "venv"))) {
    Write-Host "未找到虚拟环境，正在创建..." -ForegroundColor Yellow
    Set-Location $backendDir
    python -m venv venv
    Set-Location $scriptDir
}

# 激活虚拟环境并安装依赖
Write-Host "激活虚拟环境并检查依赖..." -ForegroundColor Green
Set-Location $backendDir
& ".\venv\Scripts\Activate.ps1"
pip install -q -r ..\requirements.txt 2>&1 | Out-Null
Set-Location $scriptDir

# 检查前端依赖
Write-Host "检查前端依赖..." -ForegroundColor Green
$frontendDir = Join-Path $scriptDir "frontend"
if (-not (Test-Path (Join-Path $frontendDir "node_modules"))) {
    Write-Host "未找到 node_modules，正在安装依赖..." -ForegroundColor Yellow
    Set-Location $frontendDir
    npm install
    Set-Location $scriptDir
}

# 启动后端服务
Write-Host "`n启动后端服务 (端口 8000)..." -ForegroundColor Cyan
$backendJob = Start-Job -ScriptBlock {
    Set-Location $using:backendDir
    & ".\venv\Scripts\python.exe" main.py
}

# 等待后端启动
Start-Sleep -Seconds 3

# 启动前端服务
Write-Host "启动前端服务 (端口 3000)..." -ForegroundColor Cyan
$frontendJob = Start-Job -ScriptBlock {
    Set-Location $using:frontendDir
    npm run dev
}

# 等待前端启动
Start-Sleep -Seconds 5

Write-Host "`n========================================" -ForegroundColor Green
Write-Host "服务启动完成！" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host "后端 API: http://localhost:8000" -ForegroundColor Yellow
Write-Host "后端文档: http://localhost:8000/docs" -ForegroundColor Yellow
Write-Host "前端应用: http://localhost:3000" -ForegroundColor Yellow
Write-Host "`n按 Ctrl+C 停止所有服务" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Green

# 等待用户中断
try {
    while ($true) {
        Start-Sleep -Seconds 1
        # 检查服务是否还在运行
        $backendState = Get-Job -Id $backendJob.Id | Select-Object -ExpandProperty State
        $frontendState = Get-Job -Id $frontendJob.Id | Select-Object -ExpandProperty State
        
        if ($backendState -eq "Failed" -or $frontendState -eq "Failed") {
            Write-Host "`n检测到服务异常，正在停止..." -ForegroundColor Red
            break
        }
    }
} catch {
    Write-Host "`n正在停止服务..." -ForegroundColor Yellow
} finally {
    # 停止所有作业
    Stop-Job -Job $backendJob, $frontendJob -ErrorAction SilentlyContinue
    Remove-Job -Job $backendJob, $frontendJob -ErrorAction SilentlyContinue
    Write-Host "服务已停止" -ForegroundColor Green
}

