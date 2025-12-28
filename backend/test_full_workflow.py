"""
Test script to verify the full workflow of the AussieStage AI application
"""
import requests
import time
import os

# Test image path
TEST_IMAGE_PATH = "test_image.jpg"

# API endpoints
BACKEND_API_URL = "http://localhost:8000/api/v1/stage_image"
FRONTEND_PROXY_URL = "http://localhost:3000/api/v1/stage_image"

def test_backend_api():
    """Test the backend API directly"""
    print("1. Testing backend API...")
    
    try:
        start_time = time.time()
        
        # Check if test image exists
        if not os.path.exists(TEST_IMAGE_PATH):
            print(f"❌ Test image not found: {TEST_IMAGE_PATH}")
            return False
        
        # Read image file
        with open(TEST_IMAGE_PATH, "rb") as f:
            files = {"file": ("test_image.jpg", f, "image/jpeg")}
            data = {"style": "modern minimalist"}
            
            # Send POST request with form data
            response = requests.post(BACKEND_API_URL, files=files, data=data)
        
        response_time = time.time() - start_time
        print(f"Backend API response time: {response_time:.2f} seconds")
        print(f"Backend API status code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Backend API success: {result.get('message', 'Success')}")
            print(f"Image URL: {result.get('image_url', 'N/A')}")
            print(f"Image Base64 present: {'Yes' if 'image_base64' in result else 'No'}")
            return True
        else:
            error_detail = response.json().get("detail", response.text)
            print(f"❌ Backend API returned error: {error_detail}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing backend API: {str(e)}")
        return False

def test_frontend_proxy():
    """Test the frontend proxy"""
    print("\n2. Testing frontend proxy...")
    
    try:
        start_time = time.time()
        
        # Check if test image exists
        if not os.path.exists(TEST_IMAGE_PATH):
            print(f"❌ Test image not found: {TEST_IMAGE_PATH}")
            return False
        
        # Read image file
        with open(TEST_IMAGE_PATH, "rb") as f:
            files = {"file": ("test_image.jpg", f, "image/jpeg")}
            data = {"style": "modern minimalist"}
            
            # Send POST request with form data
            response = requests.post(FRONTEND_PROXY_URL, files=files, data=data)
        
        response_time = time.time() - start_time
        print(f"Frontend proxy response time: {response_time:.2f} seconds")
        print(f"Frontend proxy status code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Frontend proxy success: {result.get('message', 'Success')}")
            print(f"Image URL: {result.get('image_url', 'N/A')}")
            print(f"Image Base64 present: {'Yes' if 'image_base64' in result else 'No'}")
            return True
        else:
            error_detail = response.json().get("detail", response.text)
            print(f"❌ Frontend proxy returned error: {error_detail}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing frontend proxy: {str(e)}")
        return False

if __name__ == "__main__":
    print("Testing full workflow of AussieStage AI...\n")
    
    backend_success = test_backend_api()
    frontend_success = test_frontend_proxy()
    
    print("\n" + "="*50)
    print("TEST SUMMARY")
    print("="*50)
    print(f"Backend API: {'✅ PASSED' if backend_success else '❌ FAILED'}")
    print(f"Frontend Proxy: {'✅ PASSED' if frontend_success else '❌ FAILED'}")
    
    if backend_success and frontend_success:
        print("\n🎉 All tests passed! The application is working correctly.")
    else:
        print("\n❌ Some tests failed. Please check the error messages above.")