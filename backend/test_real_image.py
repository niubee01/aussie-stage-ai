import requests
import os
import urllib.request
import mimetypes

# 下载测试图片
image_url = "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
image_path = "empty_room_test.jpg"

print("使用真实房间图片测试 API...")
print(f"下载测试图片从: {image_url}")

# 下载图片
urllib.request.urlretrieve(image_url, image_path)
print(f"图片保存成功: {image_path}")
print(f"图片大小: {os.path.getsize(image_path)} 字节")

# 获取图片的MIME类型
mime_type, _ = mimetypes.guess_type(image_path)
print(f"图片的MIME类型: {mime_type}")

# 测试 /api/v1/stage_image 端点
print("\n=== 测试 /api/v1/stage_image 端点 ===")
with open(image_path, "rb") as f:
    files = {"file": ("empty_room_test.jpg", f, mime_type)}
    data = {"style": "modern"}
    response = requests.post("http://localhost:8000/api/v1/stage_image", files=files, data=data)
    
    if response.status_code == 200:
        result = response.json()
        print(f"状态码: {response.status_code}")
        print(f"生成的图片 URL: {result.get('image_url')}")
        print(f"使用的提示词: {result.get('prompt')}")
    else:
        print(f"状态码: {response.status_code}")
        print(f"错误信息: {response.json()}")

# 测试 /api/v1/virtual_staging 端点
print("\n=== 测试 /api/v1/virtual_staging 端点 ===")
with open(image_path, "rb") as f:
    files = {"file": ("empty_room_test.jpg", f, mime_type)}
    data = {
        "room_type": "living",
        "style": "modern",
        "budget": "medium",
        "additional_requirements": "bright and airy"
    }
    response = requests.post("http://localhost:8000/api/v1/virtual_staging", files=files, data=data)
    
    if response.status_code == 200:
        result = response.json()
        print(f"状态码: {response.status_code}")
        print(f"生成的图片 URL: {result.get('data', {}).get('image_url')}")
        print(f"使用的提示词: {result.get('data', {}).get('prompt')}")
    else:
        print(f"状态码: {response.status_code}")
        print(f"错误信息: {response.json()}")

print("\n测试完成!")