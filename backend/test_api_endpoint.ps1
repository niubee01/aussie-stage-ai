# 测试 API 端点
$uri = "http://localhost:8000/api/v1/stage_image"
$filePath = "test_image.jpg"
$style = "modern"

# 创建 multipart/form-data 请求
$boundary = [System.Guid]::NewGuid().ToString()
$header = @{ "Content-Type" = "multipart/form-data; boundary=$boundary" }

# 构建请求体
$body = @"
--$boundary
Content-Disposition: form-data; name="file"; filename="test_image.jpg"
Content-Type: image/jpeg

$([System.IO.File]::ReadAllBytes($filePath) | ForEach-Object { [char][byte]$_ })
--$boundary
Content-Disposition: form-data; name="style"

$style
--$boundary--
"@

# 发送请求
try {
    $response = Invoke-WebRequest -Uri $uri -Method POST -Headers $header -Body $body
    Write-Host "Response Status: $($response.StatusCode)"
    Write-Host "Response Content: $($response.Content)"
} catch {
    Write-Host "Error: $($_.Exception.Message)"
    Write-Host "Response: $($_.ErrorDetails.Message)"
}