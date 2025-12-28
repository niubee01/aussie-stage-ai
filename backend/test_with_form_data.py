import requests
import time

# Test with form data like the actual frontend would send
print("Testing with form data...")

# Test backend API directly with form data
print("\n1. Testing backend API with form data...")
backend_url = "http://localhost:8000/api/v1/stage_image"

# Use a local test image file
test_image_path = "test_image.jpg"

try:
    # Prepare form data
    files = {'file': open(test_image_path, 'rb')}
    data = {'style': 'modern_apartment'}
    
    start_time = time.time()
    response = requests.post(backend_url, files=files, data=data, timeout=60)
    end_time = time.time()
    
    print(f"Backend API response time: {end_time - start_time:.2f} seconds")
    print(f"Backend API status code: {response.status_code}")
    
    if response.status_code == 200:
        backend_result = response.json()
        print("Backend API response:", backend_result)
        print("✅ Backend API is working correctly!")
    else:
        print("❌ Backend API returned error:", response.text)
        
except Exception as e:
    print("❌ Error calling backend API:", str(e))

# Test frontend proxy with form data
print("\n2. Testing frontend proxy with form data...")
frontend_proxy_url = "http://localhost:3000/api/v1/stage_image"

try:
    # Prepare form data
    files = {'file': open(test_image_path, 'rb')}
    data = {'style': 'modern_apartment'}
    
    start_time = time.time()
    response = requests.post(frontend_proxy_url, files=files, data=data, timeout=60)
    end_time = time.time()
    
    print(f"Frontend proxy response time: {end_time - start_time:.2f} seconds")
    print(f"Frontend proxy status code: {response.status_code}")
    
    if response.status_code == 200:
        proxy_result = response.json()
        print("Frontend proxy response:", proxy_result)
        print("✅ Frontend proxy is working correctly!")
    else:
        print("❌ Frontend proxy returned error:", response.text)
        
except Exception as e:
    print("❌ Error calling frontend proxy:", str(e))

print("\nForm data test completed!")