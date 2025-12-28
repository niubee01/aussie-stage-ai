import requests

def test_api_endpoint():
    url = "http://localhost:8000/api/v1/stage_image"
    file_path = "test_image.jpg"
    style = "modern"

    try:
        # 准备文件和表单数据
        files = {'file': open(file_path, 'rb')}
        data = {'style': style}

        # 发送请求
        response = requests.post(url, files=files, data=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")

        if response.status_code == 200:
            print("✅ API endpoint test passed!")
        else:
            print("❌ API endpoint test failed!")

    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    test_api_endpoint()