import os
import logging
from app.modules.ai.api_client import stage_image

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

async def test_api_client():
    """测试 API 客户端集成"""
    logger.info("测试 API 客户端集成...")
    
    # 使用现有的测试图片
    test_image_path = "test_image.jpg"
    
    if not os.path.exists(test_image_path):
        logger.error(f"测试图片不存在: {test_image_path}")
        return
    
    # 测试不同风格
    styles = ["modern", "scandinavian", "industrial", "bohemian"]
    
    for style in styles:
        logger.info(f"\n测试风格: {style}")
        try:
            # 调用 API 客户端
            result = await stage_image(test_image_path, style, "living room")
            logger.info(f"成功: {result}")
        except Exception as e:
            logger.error(f"失败: {str(e)}")

if __name__ == "__main__":
    import asyncio
    asyncio.run(test_api_client())