"""
本地批量处理脚本
用于处理中介发来的 Excel 文件，自动生成虚拟软装效果
"""

import os
import time
import pandas as pd
import requests
from PIL import Image, ImageDraw, ImageFont
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import logging
import asyncio
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 添加项目根目录到 Python 路径
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 导入必要的模块
from backend.prompt_engine import generate_prompt, STYLE_MAPPING
from backend.app.modules.ai.api_client import stage_image

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 定义路径
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE_DIR, 'input')
OUTPUT_DIR = os.path.join(BASE_DIR, 'output')
EXCEL_FILE = os.path.join(BASE_DIR, 'orders.xlsx')

# 创建必要的目录
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

class ImageHandler(FileSystemEventHandler):
    """
    处理图片文件的事件处理器
    """
    def __init__(self, orders_df):
        self.orders_df = orders_df
        self.processed_files = set()
    
    def on_created(self, event):
        """
        当文件创建时触发
        """
        if not event.is_directory:
            file_path = event.src_path
            file_name = os.path.basename(file_path)
            
            # 检查文件是否已经处理过
            if file_name in self.processed_files:
                return
            
            # 检查文件是否在订单列表中
            if file_name in self.orders_df['image_file'].values:
                logger.info(f"检测到订单中的图片: {file_name}")
                self.processed_files.add(file_name)
                
                # 异步处理图片
                asyncio.run(self.process_image(file_path, file_name))
    
    async def process_image(self, file_path, file_name):
        """
        处理图片文件
        """
        try:
            # 获取订单信息
            order = self.orders_df[self.orders_df['image_file'] == file_name].iloc[0]
            room_type = order['room_type']
            style_key = order['style_key']
            
            logger.info(f"处理订单: {file_name}, 房间类型: {room_type}, 风格: {style_key}")
            
            # 生成 prompt
            prompt = generate_prompt(room_type, style_key)
            logger.info(f"生成的 prompt: {prompt[:100]}...")
            
            # 调用 Replicate API 生成虚拟软装
            result = await stage_image(file_path, style_key)
            generated_image_url = result.get('image_url')
            
            if not generated_image_url:
                logger.error(f"生成图片失败，未返回图片 URL")
                return
            
            logger.info(f"生成图片成功: {generated_image_url}")
            
            # 下载生成的图片
            downloaded_image_path = await self.download_image(generated_image_url, file_name)
            
            # 添加水印
            watermarked_image_path = self.add_watermark(downloaded_image_path)
            
            logger.info(f"图片处理完成: {watermarked_image_path}")
            
        except Exception as e:
            logger.error(f"处理图片失败: {str(e)}", exc_info=True)
    
    async def download_image(self, image_url, original_file_name):
        """
        下载生成的图片
        """
        try:
            # 生成输出文件名
            base_name = os.path.splitext(original_file_name)[0]
            output_file_name = f"{base_name}_staged.jpg"
            output_path = os.path.join(OUTPUT_DIR, output_file_name)
            
            # 下载图片
            response = requests.get(image_url, timeout=30)
            response.raise_for_status()
            
            with open(output_path, 'wb') as f:
                f.write(response.content)
            
            logger.info(f"图片下载成功: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"下载图片失败: {str(e)}", exc_info=True)
            raise
    
    def add_watermark(self, image_path):
        """
        在图片右下角添加半透明水印
        """
        try:
            # 打开图片
            image = Image.open(image_path).convert('RGBA')
            
            # 创建水印文本
            text = "Virtually Staged"
            
            # 创建一个透明图层
            watermark = Image.new('RGBA', image.size, (255, 255, 255, 0))
            
            # 获取绘图对象
            draw = ImageDraw.Draw(watermark)
            
            # 尝试使用不同的字体
            try:
                # 尝试使用系统字体
                font = ImageFont.truetype("arial.ttf", 36)
            except:
                # 如果系统字体不可用，使用默认字体
                font = ImageFont.load_default()
            
            # 计算文本大小和位置
            text_bbox = draw.textbbox((0, 0), text, font=font)
            text_width = text_bbox[2] - text_bbox[0]
            text_height = text_bbox[3] - text_bbox[1]
            
            # 右下角位置，留出一些边距
            margin = 20
            x = image.width - text_width - margin
            y = image.height - text_height - margin
            
            # 绘制半透明文本
            draw.text((x, y), text, font=font, fill=(255, 255, 255, 128))
            
            # 合并图片
            watermarked = Image.alpha_composite(image, watermark)
            
            # 转换回 RGB 模式并保存
            watermarked = watermarked.convert('RGB')
            watermarked.save(image_path, "JPEG")
            
            logger.info(f"水印添加成功: {image_path}")
            return image_path
            
        except Exception as e:
            logger.error(f"添加水印失败: {str(e)}", exc_info=True)
            # 如果水印添加失败，返回原始图片路径
            return image_path

def load_orders():
    """
    加载订单 Excel 文件
    """
    try:
        if not os.path.exists(EXCEL_FILE):
            logger.error(f"订单文件不存在: {EXCEL_FILE}")
            logger.info("创建示例订单文件...")
            
            # 创建示例订单数据
            sample_data = {
                'image_file': ['room1.jpg', 'room2.jpg', 'room3.jpg'],
                'room_type': ['living_room', 'bedroom', 'kitchen'],
                'style_key': ['modern_apartment', 'clayton_student', 'coastal_vibe']
            }
            
            sample_df = pd.DataFrame(sample_data)
            sample_df.to_excel(EXCEL_FILE, index=False)
            logger.info(f"示例订单文件已创建: {EXCEL_FILE}")
            return sample_df
        
        df = pd.read_excel(EXCEL_FILE)
        logger.info(f"订单文件加载成功，共 {len(df)} 条记录")
        return df
        
    except Exception as e:
        logger.error(f"加载订单文件失败: {str(e)}", exc_info=True)
        raise

def start_monitoring():
    """
    启动文件监控
    """
    try:
        # 加载订单
        orders_df = load_orders()
        
        # 创建事件处理器
        event_handler = ImageHandler(orders_df)
        
        # 创建观察者
        observer = Observer()
        
        # 监控输入目录
        observer.schedule(event_handler, INPUT_DIR, recursive=False)
        
        # 开始监控
        observer.start()
        logger.info(f"开始监控目录: {INPUT_DIR}")
        
        # 检查目录中已有的文件
        for file_name in os.listdir(INPUT_DIR):
            file_path = os.path.join(INPUT_DIR, file_name)
            if os.path.isfile(file_path):
                event_handler.on_created(type('Event', (), {'is_directory': False, 'src_path': file_path})())
        
        # 保持运行
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            observer.stop()
        
        observer.join()
        
    except Exception as e:
        logger.error(f"启动监控失败: {str(e)}", exc_info=True)
        raise

if __name__ == "__main__":
    logger.info("启动批量处理脚本...")
    start_monitoring()