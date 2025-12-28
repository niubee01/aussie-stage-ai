import replicate
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 测试 Replicate API 连接
print("Testing Replicate API connection...")
print(f"REPLICATE_API_TOKEN is set: {'REPLICATE_API_TOKEN' in os.environ}")

# 简单的模型测试 - 使用一个文本到文本的模型
try:
    # 使用一个简单的文本模型来测试连接
    model = replicate.models.get("meta/llama-2-7b-chat")
    print(f"Successfully retrieved model: {model.name}")
    
    # 测试一个简单的文本生成
    prediction = replicate.run(
        "meta/llama-2-7b-chat:8e6975e5ed6174911a6ff3d60540dfd4844201974602551e10e9e87ab143d81e",
        input={
            "prompt": "Hello, world!",
            "max_new_tokens": 100
        }
    )
    
    print("Text generation successful:")
    for text in prediction:
        print(text, end="")
    print()
    
except Exception as e:
    print(f"Error testing Replicate API: {e}")

print("\nTest completed.")