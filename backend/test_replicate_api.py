import replicate
import os
import io
import base64
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 设置Replicate API令牌
replicate.api_key = os.getenv("REPLICATE_API_TOKEN")

# 测试函数
def test_replicate_api():
    try:
        print("测试Replicate API连接...")
        
        # 打印API令牌（只打印前几个字符，保护隐私）
        api_token = os.getenv("REPLICATE_API_TOKEN")
        print(f"API令牌已加载: {'是' if api_token else '否'}")
        if api_token:
            print(f"API令牌前缀: {api_token[:5]}...")
        
        # 测试基本的模型列表功能
        print("\n测试获取模型列表...")
        models = replicate.models.list()
        print(f"成功获取模型列表，找到 {len(models)} 个模型")
        print("前5个模型:")
        for model in models[:5]:
            print(f"  - {model.owner}/{model.name}")
        
    except Exception as e:
        print(f"错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_replicate_api()