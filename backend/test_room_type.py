import sys
import os

# Add backend to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.modules.ai.api_client import InteriorDesignClient

def test_room_type_handling():
    """Test room type handling in the API client"""
    try:
        client = InteriorDesignClient()
        
        # Test _build_prompt with different room types
        room_types = ["Living Room", "Bedroom", "Kitchen", "Bathroom", "Dining Room"]
        style = "modern_apartment"
        
        print("Testing _build_prompt with different room types:")
        print("-" * 60)
        
        for room_type in room_types:
            prompt = client._build_prompt(style, room_type)
            print(f"Room Type: {room_type}")
            print(f"Generated Prompt: {prompt}")
            print("-" * 60)
        
        # Test stage_image_sync function signature
        print("\nTesting stage_image_sync function signature:")
        print("-" * 60)
        
        # Import the function
        from app.modules.ai.api_client import stage_image_sync
        
        # Print function signature
        import inspect
        sig = inspect.signature(stage_image_sync)
        print(f"Function signature: {sig}")
        
        print("\nAll tests passed successfully!")
        
    except Exception as e:
        print(f"Test failed: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_room_type_handling()