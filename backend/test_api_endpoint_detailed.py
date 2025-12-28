import requests
import os

def test_api_endpoint():
    url = "http://localhost:8000/api/v1/stage_image"
    file_path = "test_image.jpg"
    style = "modern"

    try:
        # Get the file extension
        file_extension = os.path.splitext(file_path)[1].lower()
        
        # Map file extensions to MIME types
        mime_types = {
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.png': 'image/png',
            '.gif': 'image/gif',
            '.webp': 'image/webp'
        }
        
        # Get the appropriate MIME type
        content_type = mime_types.get(file_extension, 'application/octet-stream')
        print(f"Using content type: {content_type}")

        # Prepare files with proper content type
        files = {'file': (os.path.basename(file_path), open(file_path, 'rb'), content_type)}
        data = {'style': style}

        # Send request with headers
        headers = {'Accept': 'application/json'}
        response = requests.post(url, files=files, data=data, headers=headers)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        print(f"Request Headers: {dict(response.request.headers)}")

        if response.status_code == 200:
            print("✅ API endpoint test passed!")
        else:
            print("❌ API endpoint test failed!")

    except Exception as e:
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_api_endpoint()