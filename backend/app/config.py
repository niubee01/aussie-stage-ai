"""
配置模块，用于加载环境变量
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """
    应用配置类
    """
    # 应用基本配置
    APP_NAME: str = "AussieStage AI"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # API 配置
    REPLICATE_API_TOKEN: Optional[str] = None
    OPENAI_API_KEY: Optional[str] = None
    
    # Supabase 配置
    SUPABASE_URL: Optional[str] = None
    SUPABASE_KEY: Optional[str] = None
    
    # 其他配置
    MAX_RETRY_ATTEMPTS: int = 3
    RETRY_DELAY_SECONDS: int = 2
    
    class Config:
        env_file = "../.env"  # 修改为相对于backend目录的正确路径
        case_sensitive = True


# 创建全局配置实例
settings = Settings()