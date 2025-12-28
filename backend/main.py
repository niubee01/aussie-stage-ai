"""
FastAPI 后端服务主入口文件
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# 强制定位到根目录的 .env 文件
BASE_DIR = Path(__file__).resolve().parent.parent
env_path = BASE_DIR / '.env'

# 加载环境变量
load_dotenv(dotenv_path=env_path)

# 调试打印
api_token = os.getenv("REPLICATE_API_TOKEN")
print(f"DEBUG: .env path: {env_path}")
print(f"DEBUG: Token loaded? {'Yes' if api_token else 'No'}")

# 设置给 Replicate
os.environ["REPLICATE_API_TOKEN"] = api_token or ""

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.api.endpoints import virtual_staging, health
from app.config import settings
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 创建限流器，使用IP地址作为键
limiter = Limiter(key_func=get_remote_address)

# 创建 FastAPI 应用实例
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AussieStage AI - 虚拟软装自动化平台"
)

# 注册限流异常处理器
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该设置具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(health.router, prefix="/health", tags=["健康检查"])
app.include_router(virtual_staging.router, prefix="/api/v1", tags=["虚拟软装"])

# 根路径
@app.get("/")
@limiter.limit("10/second")  # 限制每秒最多10次请求
async def root(request: Request):
    return {
        "message": "Welcome to AussieStage AI API",
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }

# 全局异常处理
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    error_message = str(exc)
    print(f"CRITICAL ERROR: {error_message}")
    logger.error(f"Global exception: {error_message}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": f"Internal server error: {error_message}"}
    )

# 启动事件
@app.on_event("startup")
async def startup_event():
    logger.info("Starting up AussieStage AI backend service...")
    # 这里可以添加启动时需要执行的代码，如数据库连接等

# 关闭事件
@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down AussieStage AI backend service...")
    # 这里可以添加关闭时需要执行的代码，如关闭数据库连接等

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)