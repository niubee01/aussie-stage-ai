"""
测试使用nateraw/virtual-staging模型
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

def test_virtual_staging_model():
    try:
        print("测试nateraw/virtual-staging模型...")
        
        # 创建一个简单的测试图片文件（1x1 像素的红色图片）
        test_image_path = "test_image_virtual.jpg"
        from PIL import Image
        img = Image.new('RGB', (1, 1), color='red')
        img.save(test_image_path)
        print(f"创建了测试图片文件: {test_image_path}")
        
        # 测试方法: 使用BytesIO
        print("\n测试方法: 使用BytesIO...")
        try:
            with open(test_image_path, "rb") as f:
                image_content = f.read()
            
            result = replicate.run(
                "nateraw/virtual-staging:b443b60031b42b14647621a45580c137f275b3872a737145a84699a7c4f1a9ac",
                input={
                    "prompt": "A beautiful modern style room with modern furniture and decor",
                    "image": io.BytesIO(image_content)
                }
            )
            print(f"成功: {result}")
        except Exception as e:
            print(f"失败: {str(e)}")
            import traceback
            traceback.print_exc()
        
        # 清理测试文件
        os.remove(test_image_path)
        print(f"\n清理了测试图片文件: {test_image_path}")
        
    except Exception as e:
        print(f"测试失败: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_virtual_staging_model()