#!/usr/bin/env python3
"""
测试AI API的脚本
"""
import requests
import json
import os

# 测试数据
test_image_path = "test_image.jpg"
test_style = "modern_apartment"

# 检查测试图片是否存在
if not os.path.exists(test_image_path):
    print(f"错误: 测试图片 {test_image_path} 不存在")
    exit(1)

# 测试 stage_image 端点
print("Testing /api/v1/stage_image endpoint...")
try:
    # 明确指定文件的 content_type
    files = {"file": ("test_image.jpg", open(test_image_path, "rb"), "image/jpeg")}
    data = {"style": test_style}
    
    response = requests.post(
        "http://localhost:8000/api/v1/stage_image",
        files=files,
        data=data
    )
    
    print(f"Status code: {response.status_code}")
    print(f"Response: {response.text}")
    
except Exception as e:
    print(f"Error: {str(e)}")

# 测试 virtual_staging 端点
print("\nTesting /api/v1/virtual_staging endpoint...")
try:
    # 明确指定文件的 content_type 并添加 room_type 参数
    files = {"file": ("test_image.jpg", open(test_image_path, "rb"), "image/jpeg")}
    data = {
        "room_type": "living room",  # 添加必填的 room_type 参数
        "prompt": "A modern living room with minimalist furniture",
        "style": test_style
    }
    
    response = requests.post(
        "http://localhost:8000/api/v1/virtual_staging",
        files=files,
        data=data
    )
    
    print(f"Status code: {response.status_code}")
    print(f"Response: {response.text}")
    
except Exception as e:
    print(f"Error: {str(e)}")