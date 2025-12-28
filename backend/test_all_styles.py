import requests
import os

# 测试所有前端支持的风格
styles_to_test = [
    "modern_apartment",
    "clayton_student",
    "coastal_vibe",
    "industrial_loft",
    "hamptons_style",
    "scandinavian",
    "mid_century_modern",
    "bohemian"
]

# 测试图片路径
test_image_path = "test_image.jpg"

# 确保测试图片存在
if not os.path.exists(test_image_path):
    print(f"❌ 测试图片不存在: {test_image_path}")
    exit(1)

print("🚀 开始测试所有风格...")
print(f"测试图片: {test_image_path}")
print(f"图片大小: {os.path.getsize(test_image_path)} bytes")
print()

for style in styles_to_test:
    print(f"📋 测试风格: {style}")
    
    try:
        # 准备请求数据
        files = {
            'file': (os.path.basename(test_image_path), open(test_image_path, 'rb'), 'image/jpeg')
        }
        data = {
            'style': style
        }
        
        # 发送请求
        response = requests.post('http://localhost:8000/api/v1/stage_image', files=files, data=data)
        
        # 检查响应
        if response.status_code == 200:
            result = response.json()
            print(f"✅ 成功! 状态码: {response.status_code}")
            print(f"   消息: {result.get('message')}")
            print(f"   图片URL: {result.get('image_url')}")
            print(f"   风格: {result.get('style')}")
        else:
            print(f"❌ 失败! 状态码: {response.status_code}")
            print(f"   错误: {response.text}")
            
    except Exception as e:
        print(f"❌ 异常: {str(e)}")
    
    print()

print("🎉 所有风格测试完成!")