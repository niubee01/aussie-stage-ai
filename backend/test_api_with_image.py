"""
测试 API 端点
使用实际的图片文件进行测试
"""
import requests
import os
import mimetypes

# API 端点 URL
API_BASE_URL = "http://localhost:8000/api/v1"

def test_stage_image():
    """测试 stage_image 端点"""
    url = f"{API_BASE_URL}/stage_image"
    
    # 检查是否有测试图片文件
    test_image_path = "test_image.jpg"
    if not os.path.exists(test_image_path):
        # 创建一个简单的测试图片文件（1x1 像素的红色图片）
        from PIL import Image
        img = Image.new('RGB', (1, 1), color='red')
        img.save(test_image_path)
        print(f"创建了测试图片文件: {test_image_path}")
    
    # 检查文件的 MIME 类型
    mime_type, _ = mimetypes.guess_type(test_image_path)
    print(f"测试图片的 MIME 类型: {mime_type}")
    print(f"测试图片的大小: {os.path.getsize(test_image_path)} 字节")
    
    # 准备文件和数据
    files = {
        'file': (os.path.basename(test_image_path), open(test_image_path, 'rb'), mime_type)
    }
    data = {
        'style': 'modern'
    }
    
    # 发送请求
    print("\n测试 /api/v1/stage_image 端点...")
    response = requests.post(url, files=files, data=data)
    
    # 打印结果
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.json()}")
    
    # 关闭文件
    files['file'][1].close()

def test_virtual_staging():
    """测试 virtual_staging 端点"""
    url = f"{API_BASE_URL}/virtual_staging"
    
    # 检查是否有测试图片文件
    test_image_path = "test_image.jpg"
    if not os.path.exists(test_image_path):
        # 创建一个简单的测试图片文件（1x1 像素的红色图片）
        from PIL import Image
        img = Image.new('RGB', (1, 1), color='red')
        img.save(test_image_path)
        print(f"创建了测试图片文件: {test_image_path}")
    
    # 检查文件的 MIME 类型
    mime_type, _ = mimetypes.guess_type(test_image_path)
    print(f"测试图片的 MIME 类型: {mime_type}")
    print(f"测试图片的大小: {os.path.getsize(test_image_path)} 字节")
    
    # 准备文件和数据
    files = {
        'file': (os.path.basename(test_image_path), open(test_image_path, 'rb'), mime_type)
    }
    data = {
        'room_type': 'living',
        'style': 'modern',
        'budget': 'medium',
        'additional_requirements': 'bright and airy'
    }
    
    # 发送请求
    print("\n测试 /api/v1/virtual_staging 端点...")
    response = requests.post(url, files=files, data=data)
    
    # 打印结果
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.json()}")
    
    # 关闭文件
    files['file'][1].close()

if __name__ == "__main__":
    # 安装必要的依赖
    try:
        import PIL
    except ImportError:
        print("正在安装必要的依赖...")
        import subprocess
        subprocess.run(["pip", "install", "Pillow"])
    
    # 运行测试
    test_stage_image()
    test_virtual_staging()