import os
import sys
import logging
import asyncio
from dotenv import load_dotenv

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Load environment variables from .env file
load_dotenv(dotenv_path=r"d:\trae project\test 1\aussie-stage-ai\.env")
logger.info(f"REPLICATE_API_TOKEN loaded: {'Yes' if os.getenv('REPLICATE_API_TOKEN') else 'No'}")

# Add backend to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.modules.ai.api_client import stage_image

async def test_api_client():
    """Test the API client directly"""
    try:
        logger.info("Testing API client...")
        
        # Test with a sample image
        test_image_path = "test_image.jpg"
        
        # Check if test image exists
        if not os.path.exists(test_image_path):
            logger.error(f"Test image not found: {test_image_path}")
            logger.info("Please download a test image first.")
            return False
        
        # Test the stage_image function
        logger.info("Calling stage_image...")
        result = await stage_image(test_image_path, "modern", "living room")
        
        logger.info(f"Result: {result}")
        logger.info("API client test passed!")
        return True
        
    except Exception as e:
        logger.error(f"API client test failed: {str(e)}")
        import traceback
        logger.error(traceback.format_exc())
        return False

if __name__ == "__main__":
    asyncio.run(test_api_client())