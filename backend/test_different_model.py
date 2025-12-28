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

def test_different_model():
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
        
        # 尝试使用 stability-ai/stable-diffusion 模型
        print("\n测试 stability-ai/stable-diffusion 模型...")
        
        payload = {
            "version": "27b93a2413e7f36cd83da926f3656280b2931564ff050bf9575f1fdf9bcd7478",
            "input": {
                "prompt": "A beautiful modern room",
                "image": image_uri
            }
        }
        
        headers = {
            "Authorization": f"Token {api_token}",
            "Content-Type": "application/json"
        }
        
        response = requests.post(
            "https://api.replicate.com/v1/predictions",
            headers=headers,
            json=payload
        )
        
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        # 尝试使用另一个模型
        print("\n\n测试 replicate/hello-world 模型 (不需要图像)...")
        
        payload = {
            "version": "5c7d5dc6dd8bf75c1acaa8565735e7986bc5b66206b55cca93cb72c9bf15ccaa",
            "input": {
                "text": "Hello, world!"
            }
        }
        
        response = requests.post(
            "https://api.replicate.com/v1/predictions",
            headers=headers,
            json=payload
        )
        
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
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
    test_different_model()