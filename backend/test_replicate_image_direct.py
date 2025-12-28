import os
import base64
import io
import replicate
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 设置 Replicate API 密钥
replicate.api_key = os.getenv("REPLICATE_API_TOKEN")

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

def test_replicate_image():
    test_image_path = create_test_image()
    
    try:
        print(f"测试图片路径: {test_image_path}")
        
        # 测试 1: 使用文件路径直接传递
        print("\n测试 1: 使用文件路径直接传递")
        try:
            with open(test_image_path, "rb") as f:
                result = replicate.run(
                    "black-forest-labs/flux-fill-dev:a053f84125613d83e65328a289e14eb6639e10725c243e8fb0c24128e5573f4c",
                    input={
                        "prompt": "A beautiful room",
                        "image": f
                    }
                )
                print(f"成功! 结果: {result}")
        except Exception as e:
            print(f"失败: {str(e)}")
        
        # 测试 2: 使用 BytesIO
        print("\n测试 2: 使用 BytesIO")
        try:
            with open(test_image_path, "rb") as f:
                image_content = f.read()
            image_file = io.BytesIO(image_content)
            image_file.seek(0)
            
            result = replicate.run(
                "black-forest-labs/flux-fill-dev:a053f84125613d83e65328a289e14eb6639e10725c243e8fb0c24128e5573f4c",
                input={
                    "prompt": "A beautiful room",
                    "image": image_file
                }
            )
            print(f"成功! 结果: {result}")
        except Exception as e:
            print(f"失败: {str(e)}")
        
        # 测试 3: 使用 base64 编码
        print("\n测试 3: 使用 base64 编码")
        try:
            with open(test_image_path, "rb") as f:
                image_content = f.read()
            
            # 直接传递字节数据
            result = replicate.run(
                "black-forest-labs/flux-fill-dev:a053f84125613d83e65328a289e14eb6639e10725c243e8fb0c24128e5573f4c",
                input={
                    "prompt": "A beautiful room",
                    "image": image_content
                }
            )
            print(f"成功! 结果: {result}")
        except Exception as e:
            print(f"失败: {str(e)}")
            
    finally:
        # 清理测试文件
        if os.path.exists(test_image_path):
            os.unlink(test_image_path)
            print(f"\n清理测试文件: {test_image_path}")

if __name__ == "__main__":
    test_replicate_image()