"""
测试使用最新版本的模型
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

def test_latest_model():
    try:
        print("测试获取最新版本的模型...")
        
        # 获取模型列表
        print("\n获取模型列表...")
        models = replicate.models.list()
        print(f"找到 {len(models)} 个模型")
        
        # 查找与室内设计相关的模型
        print("\n查找与室内设计相关的模型...")
        design_models = []
        for model in models[:50]:  # 只查看前50个模型
            model_name = f"{model.owner}/{model.name}"
            if any(keyword in model_name.lower() for keyword in ["staging", "design", "interior", "room"]):
                design_models.append(model_name)
        
        if design_models:
            print("找到相关模型:")
            for model in design_models:
                print(f"  - {model}")
        else:
            print("未找到相关模型")
        
        # 测试使用一个通用的图像生成模型
        print("\n测试使用通用图像生成模型...")
        test_image_path = "test_image_generic.jpg"
        
        from PIL import Image
        img = Image.new('RGB', (100, 100), color='red')
        img.save(test_image_path)
        print(f"创建了测试图片文件: {test_image_path}")
        
        # 尝试使用stability-ai/stable-diffusion模型
        try:
            print("\n测试使用stability-ai/stable-diffusion...")
            with open(test_image_path, "rb") as f:
                image_content = f.read()
            
            result = replicate.run(
                "stability-ai/stable-diffusion",
                input={
                    "prompt": "A beautiful modern style room with modern furniture and decor",
                    "image": io.BytesIO(image_content),
                    "num_outputs": 1
                }
            )
            print(f"成功: {result}")
        except Exception as e:
            print(f"失败: {str(e)}")
        
        # 清理测试文件
        os.remove(test_image_path)
        print(f"\n清理了测试图片文件: {test_image_path}")
        
    except Exception as e:
        print(f"测试失败: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_latest_model()