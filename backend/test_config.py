"""
测试配置加载
"""
import os
from app.config import settings

print("测试配置加载...")
print(f"REPLICATE_API_TOKEN: {settings.REPLICATE_API_TOKEN}")
print(f"MAX_RETRY_ATTEMPTS: {settings.MAX_RETRY_ATTEMPTS}")
print(f"RETRY_DELAY_SECONDS: {settings.RETRY_DELAY_SECONDS}")
print(f"APP_NAME: {settings.APP_NAME}")
print(f"APP_VERSION: {settings.APP_VERSION}")
print(f"DEBUG: {settings.DEBUG}")

# 测试环境变量
print("\n测试环境变量...")
print(f"REPLICATE_API_TOKEN from env: {os.getenv('REPLICATE_API_TOKEN')}")