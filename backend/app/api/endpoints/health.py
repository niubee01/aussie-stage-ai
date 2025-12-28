"""
健康检查API端点
"""
from fastapi import APIRouter, Depends
from app.config import settings

router = APIRouter()

@router.get("/check")
async def health_check():
    """
    健康检查端点
    """
    return {
        "status": "healthy",
        "app_name": settings.APP_NAME,
        "version": settings.APP_VERSION
    }