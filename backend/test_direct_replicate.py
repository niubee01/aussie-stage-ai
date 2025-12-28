"""
直接测试Replicate API的图像传递方式
"""
import replicate
import os
import io
import base64
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 设置Replicate API令牌
replicate.api_key = os.getenv("REPLICATE_API_TOKEN")

def test_direct_replicate():
    try:
        print("测试Replicate API直接调用...")
        
        # 创建一个简单的测试图片文件（1x1 像素的红色图片）
        test_image_path = "test_image_direct.jpg"
        from PIL import Image
        img = Image.new('RGB', (1, 1), color='red')
        img.save(test_image_path)
        print(f"创建了测试图片文件: {test_image_path}")
        
        # 测试方法1: 使用BytesIO
        print("\n测试方法1: 使用BytesIO...")
        try:
            with open(test_image_path, "rb") as f:
                image_content = f.read()
            
            result = replicate.run(
                "black-forest-labs/flux-fill-dev",
                input={
                    "prompt": "A beautiful modern style room with modern furniture and decor",
                    "image": io.BytesIO(image_content),
                    "num_outputs": 1
                }
            )
            print(f"方法1成功: {result}")
        except Exception as e:
            print(f"方法1失败: {str(e)}")
        
        # 测试方法2: 直接传递文件路径
        print("\n测试方法2: 直接传递文件路径...")
        try:
            result = replicate.run(
                "black-forest-labs/flux-fill-dev",
                input={
                    "prompt": "A beautiful modern style room with modern furniture and decor",
                    "image": test_image_path,
                    "num_outputs": 1
                }
            )
            print(f"方法2成功: {result}")
        except Exception as e:
            print(f"方法2失败: {str(e)}")
        
        # 测试方法3: 使用base64
        print("\n测试方法3: 使用base64...")
        try:
            with open(test_image_path, "rb") as f:
                image_content = f.read()
            
            base64_image = base64.b64encode(image_content).decode('utf-8')
            image_uri = f"data:image/jpeg;base64,{base64_image}"
            
            result = replicate.run(
                "black-forest-labs/flux-fill-dev",
                input={
                    "prompt": "A beautiful modern style room with modern furniture and decor",
                    "image": image_uri,
                    "num_outputs": 1
                }
            )
            print(f"方法3成功: {result}")
        except Exception as e:
            print(f"方法3失败: {str(e)}")
        
        # 清理测试文件
        os.remove(test_image_path)
        print(f"\n清理了测试图片文件: {test_image_path}")
        
    except Exception as e:
        print(f"测试失败: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_direct_replicate()