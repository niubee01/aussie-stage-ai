"""
检查测试图片文件的脚本
"""
import os
import imghdr

image_path = "test_image.jpg"

print(f"检查文件: {image_path}")
print(f"文件大小: {os.path.getsize(image_path)} 字节")

# 检查文件类型
img_type = imghdr.what(image_path)
print(f"图片类型: {img_type}")

if img_type:
    print("这是一个有效的图片文件!")
else:
    print("这不是一个有效的图片文件!")

# 读取文件内容的前几个字节
with open(image_path, "rb") as f:
    header = f.read(10)
    print(f"文件头部字节: {header}")