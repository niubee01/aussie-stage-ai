import replicate
import os
from io import BytesIO
from dotenv import load_dotenv
from PIL import Image

# 加载环境变量
load_dotenv()

# 创建一个测试图片
test_image_path = "test_image.jpg"
img = Image.new('RGB', (100, 100), color='red')
img.save(test_image_path)
print(f"Created test image: {test_image_path}")

# 测试不同的图片传递方式
try:
    print("\nTesting with file path...")
    # 尝试使用文件路径
    result = replicate.run(
        "black-forest-labs/flux-fill-dev:a053f84125613d83e65328a289e14eb6639e10725c243e8fb0c24128e5573f4c",
        input={
            "image": open(test_image_path, "rb"),
            "prompt": "A beautiful room",
            "style": "modern"
        }
    )
    print(f"Result with file path: {result}")
    
except Exception as e:
    print(f"Error with file path: {e}")

try:
    print("\nTesting with BytesIO...")
    # 尝试使用 BytesIO
    with open(test_image_path, "rb") as f:
        image_content = f.read()
    image_io = BytesIO(image_content)
    
    result = replicate.run(
        "black-forest-labs/flux-fill-dev:a053f84125613d83e65328a289e14eb6639e10725c243e8fb0c24128e5573f4c",
        input={
            "image": image_io,
            "prompt": "A beautiful room",
            "style": "modern"
        }
    )
    print(f"Result with BytesIO: {result}")
    
except Exception as e:
    print(f"Error with BytesIO: {e}")

# 清理测试文件
if os.path.exists(test_image_path):
    os.remove(test_image_path)
    print(f"\nCleaned up test image: {test_image_path}")

print("\nTest completed.")