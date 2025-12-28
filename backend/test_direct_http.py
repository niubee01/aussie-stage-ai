import os
import base64
import requests
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 获取 API 密钥
api_token = os.getenv("REPLICATE_API_TOKEN")

# 创建一个简单的测试图像
def create_test_image():
    from PIL import Image, ImageDraw
    import tempfile
    
    # 创建一个 100x100 的红色图像
    img = Image.new('RGB', (100, 100), color='red')
    draw = ImageDraw.Draw(img)
    draw.text((10, 10), "Test", fill=(255, 255, 255))
    
    # 保存到临时文件
    temp_file = tempfile.NamedTemporaryFile(suffix='.jpg', delete=False)
    img.save(temp_file, format='JPEG')
    temp_file.close()
    
    return temp_file.name

def test_direct_http_request():
    test_image_path = create_test_image()
    
    try:
        print(f"测试图片路径: {test_image_path}")
        
        # 读取图像并编码为 base64
        with open(test_image_path, "rb") as f:
            image_content = f.read()
        
        # 将图像编码为 base64
        image_base64 = base64.b64encode(image_content).decode('utf-8')
        image_uri = f"data:image/jpeg;base64,{image_base64}"
        
        print(f"图像大小: {len(image_content)} 字节")
        print(f"Base64 编码后长度: {len(image_uri)} 字符")
        
        # 准备请求数据
        payload = {
            "version": "a053f84125613d83e65328a289e14eb6639e10725c243e8fb0c24128e5573f4c",
            "input": {
                "prompt": "A beautiful modern room",
                "image": image_uri
            }
        }
        
        # 发送请求
        headers = {
            "Authorization": f"Token {api_token}",
            "Content-Type": "application/json"
        }
        
        print("\n发送请求到 Replicate API...")
        response = requests.post(
            "https://api.replicate.com/v1/predictions",
            headers=headers,
            json=payload
        )
        
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 201:
            # 获取预测 ID
            prediction_id = response.json().get("id")
            print(f"\n预测 ID: {prediction_id}")
            
            # 轮询获取结果
            print("\n轮询获取结果...")
            for _ in range(20):  # 最多轮询 20 次
                result_response = requests.get(
                    f"https://api.replicate.com/v1/predictions/{prediction_id}",
                    headers=headers
                )
                
                result_data = result_response.json()
                status = result_data.get("status")
                
                print(f"状态: {status}")
                
                if status == "succeeded":
                    print(f"成功! 结果: {result_data.get('output')}")
                    break
                elif status == "failed":
                    print(f"失败: {result_data.get('error')}")
                    break
                
                import time
                time.sleep(2)
                
    except Exception as e:
        print(f"发生错误: {str(e)}")
        import traceback
        traceback.print_exc()
        
    finally:
        # 清理测试文件
        if os.path.exists(test_image_path):
            os.unlink(test_image_path)
            print(f"\n清理测试文件: {test_image_path}")

if __name__ == "__main__":
    test_direct_http_request()