import requests
import os
import mimetypes

# 测试图片路径
test_image_path = "d:\\trae project\\test 1\\aussie-stage-ai\\backend\\empty_room_test.jpg"

# 检查文件是否存在
if not os.path.exists(test_image_path):
    print(f"测试图片不存在: {test_image_path}")
else:
    print(f"测试图片存在: {test_image_path}")
    
    # 检查文件MIME类型
    mime_type, _ = mimetypes.guess_type(test_image_path)
    print(f"文件MIME类型: {mime_type}")
    
    # 准备表单数据
    form_data = {
        'style': 'modern_apartment'
    }
    
    # 发送请求
    files = {'file': (os.path.basename(test_image_path), open(test_image_path, 'rb'), mime_type)}
    
    try:
        response = requests.post(
            'http://localhost:8000/api/v1/stage_image',
            files=files,
            data=form_data
        )
        
        print(f"状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
    except Exception as e:
        print(f"请求失败: {str(e)}")