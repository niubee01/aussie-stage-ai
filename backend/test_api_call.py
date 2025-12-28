"""
测试后端API的脚本
"""
import requests
import os

# 测试图片路径
image_path = "test_image.jpg"

# 确保图片存在
if not os.path.exists(image_path):
    print(f"错误: 测试图片 {image_path} 不存在")
    exit(1)

# API端点
url = "http://127.0.0.1:8000/api/v1/stage_image"

# 请求数据
data = {
    "style": "modern_apartment"
}

# 文件数据 - 显式设置MIME类型
files = {
    "file": ("test_image.jpg", open(image_path, "rb"), "image/jpeg")
}

try:
    print("发送请求到后端API...")
    response = requests.post(url, data=data, files=files)
    
    print(f"响应状态码: {response.status_code}")
    print(f"响应内容: {response.text}")
    
    if response.status_code == 200:
        print("API调用成功!")
    else:
        print("API调用失败!")
        
except Exception as e:
    print(f"请求失败: {str(e)}")
finally:
    files["file"][1].close()