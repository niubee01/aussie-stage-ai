"""
测试 AI API 客户端模块
"""
import asyncio
import os
from app.modules.ai.api_client import stage_image

async def test_stage_image():
    """测试 stage_image 函数"""
    try:
        # 使用一个示例图片路径（如果不存在，会抛出异常）
        test_image_path = "test_image.jpg"
        
        # 创建一个空文件作为测试
        with open(test_image_path, "w") as f:
            f.write("test")
        
        # 测试调用
        result = await stage_image(test_image_path, "modern")
        print("测试成功:", result)
        
    except Exception as e:
        print("测试失败:", str(e))
        import traceback
        traceback.print_exc()
        
    finally:
        # 清理测试文件
        if os.path.exists(test_image_path):
            os.remove(test_image_path)

if __name__ == "__main__":
    asyncio.run(test_stage_image())