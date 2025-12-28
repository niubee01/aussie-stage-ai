import requests
import os

# 测试图片路径
test_image_path = "d:\\trae project\\test 1\\aussie-stage-ai\\backend\\empty_room_test.jpg"

# 检查文件是否存在
if not os.path.exists(test_image_path):
    print(f"测试图片不存在: {test_image_path}")
else:
    print(f"测试图片存在: {test_image_path}")
    
    # 准备表单数据（模拟前端发送的格式）
    form_data = {
        'style': 'modern_apartment'
    }
    
    # 发送请求（不指定content_type，模拟前端可能的情况）
    files = {'file': open(test_image_path, 'rb')}
    
    try:
        response = requests.post(
            'http://localhost:8000/api/v1/stage_image',
            files=files,
            data=form_data
        )
        
        print(f"状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"生成的图片URL: {data.get('image_url')}")
            print("✅ 测试成功！后端现在可以处理没有明确content_type的图片上传了。")
            
    except Exception as e:
        print(f"请求失败: {str(e)}")