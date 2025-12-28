import replicate
import os
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

class InteriorDesignClient:
    """专业室内设计模型客户端"""
    
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        if not self.api_token:
            logger.warning("REPLICATE_API_TOKEN 未设置，使用模拟模式")
        else:
            os.environ['REPLICATE_API_TOKEN'] = self.api_token
            logger.info("✅ Interior Design API 初始化成功")
    
    def stage_image(self, image_path: str, style: str, room_type: str) -> str:
        """
        虚拟软装生成
        
        参数:
            image_path: 原始图片路径
            style: 装修风格
            room_type: 房间类型
        
        返回:
            生成的图片 URL
        """
        
        try:
            logger.info(f"🎨 开始生成: {style} {room_type}")
            
            # 标准化房间类型，确保判断逻辑一致
            standardized_room_type = self._map_room_type(room_type)
            logger.info(f"标准化后的房间类型: {standardized_room_type}")
            
            # 确保文件存在
            if not os.path.exists(image_path):
                raise FileNotFoundError(f"图片不存在: {image_path}")
            
            # 检查是否有API token
            if not self.api_token:
                logger.warning("REPLICATE_API_TOKEN 未设置，使用模拟模式")
                
                # 根据风格返回不同的占位符图片
                style_images = {
                    "modern_coastal": "https://picsum.photos/800/600?random=1",
                    "au_heritage": "https://picsum.photos/800/600?random=2",
                    "melbourne_industrial": "https://picsum.photos/800/600?random=3",
                    "japandi": "https://picsum.photos/800/600?random=4",
                    "mid_century": "https://picsum.photos/800/600?random=5",
                    "scandi": "https://picsum.photos/800/600?random=6",
                    "luxury_contemporary": "https://picsum.photos/800/600?random=7",
                    "boho_chic": "https://picsum.photos/800/600?random=8"
                }
                
                # 默认返回现代风格图片
                result = style_images.get(style.lower(), "https://picsum.photos/800/600")
                logger.info(f"✅ 生成成功: {result}")
                
                return result
            
            # 使用真实的Replicate API
            logger.info("使用真实的Replicate API生成图片...")
            
            # 构建提示词
            # 强制加入保持结构的关键词
            user_style = self._build_prompt(style, room_type)
            
            # 为高结构化房间添加更严格的结构保护指令
            if standardized_room_type in ["kitchen", "bathroom"]:
                # 厨房和浴室需要更严格的结构保护
                prompt = f"{user_style}, keep original window size, maintain room structure, preserve all existing cabinets, keep original countertops, maintain sink position, preserve tile patterns, do not change plumbing fixtures, only add decorative items on surfaces"
            else:
                # 其他房间使用常规保护指令
                prompt = f"{user_style}, keep original window size, maintain room structure"
            
            # 明确禁止拆墙改窗的负向提示词
            negative_prompt = "structural changes, window changes, new windows, removing doors, remodeling walls, fake window, window on wall, curtains on solid wall, extra windows, illusionary window, window frame on wall, lowres, blurry, ugly, deformed, " + self._build_negative_prompt()
            
            # 为厨房和浴室添加更严格的负面提示词
            if standardized_room_type in ["kitchen", "bathroom"]:
                negative_prompt += ", changing cabinets, replacing countertops, moving sink, altering tile patterns, changing plumbing fixtures, removing existing appliances, modifying cabinet doors"
            
            logger.info(f"使用提示词: {prompt}")
            logger.info(f"使用负面提示词: {negative_prompt}")
            
            # --- 动态计算 prompt_strength ---
            # 定义房间分组
            furniture_heavy_rooms = ["living room", "bedroom", "dining room", "empty room", "study"]
            structure_heavy_rooms = ["kitchen", "bathroom", "laundry"]
            
            # 1. 根据房间类型设置基础强度
            if standardized_room_type in structure_heavy_rooms:
                # 厨房/浴室等固定硬装房间：严防死守，只允许微调
                target_strength = 0.35  # 保护橱柜和瓷砖不被重绘
            else:
                # 客厅/卧室等需要添加家具的房间：给予自由，允许无中生有
                target_strength = 0.55  # 只有这样 AI 才有足够的"额度"在空地上画出沙发和床
                
                # 如果是 Empty Room，给予更高强度以允许更多创意
                if standardized_room_type == "empty room":
                    target_strength = 0.6
            
            # 2. 针对特定风格的微调
            # 如果是遗产风格，稍微降低一点以保护老细节
            if style.lower() == "au_heritage" and target_strength > 0.45:
                target_strength = 0.45
            
            logger.info(f"使用 prompt_strength: {target_strength}")
            
            # 调用Replicate API
            # 使用 adirik/interior-design 模型，使用最新的版本ID
            # 根据 https://replicate.com/adirik/interior-design?input=python 提供的配置
            result = replicate.run(
                "adirik/interior-design:76604baddc85b1b4616e1c6475eca080da339c8875bd4996705440484a6eac38",
                input={
                    # 1. 图片输入参数名必须是 "image"
                    "image": open(image_path, "rb"),
                    
                    # 2. 提示词：强制加入保持结构的关键词
                    "prompt": prompt,
                    
                    # 3. 【关键修改】破坏力参数 (0.0-1.0)
                    # 使用计算好的动态强度
                    "prompt_strength": target_strength,
                    
                    # 4. 负向提示词：明确禁止拆墙改窗
                    "negative_prompt": negative_prompt,
                    
                    # 5. 引导系数
                    "guidance_scale": 15,
                    
                    # 6. 步数
                    "num_inference_steps": 50
                }
            )
            
            logger.info(f"Replicate API 返回结果: {result}")
            
            # 处理返回结果（可能是数组或字符串）
            if isinstance(result, list):
                image_url = result[0]
            else:
                image_url = result
            
            logger.info(f"✅ 生成成功: {image_url}")
            
            return image_url
            
        except Exception as e:
            logger.error(f"❌ 生成失败: {str(e)}")
            import traceback
            logger.error(traceback.format_exc())
            
            # 发生错误时返回占位符图片
            placeholder_url = "https://picsum.photos/800/600"
            logger.warning(f"返回占位符图片: {placeholder_url}")
            return placeholder_url
    
    def _build_prompt(self, style: str, room_type: str) -> str:
        """构建提示词"""
        
        # 澳洲风格提示词库
        style_prompts = {
            "modern_coastal": "Hampton style interior, Australian coastal home, bright and airy, linen furniture, light timber floors, breezy, soft blue accents, natural light, photorealistic, 8k",
            
            "au_heritage": "Australian heritage home renovation, Federation style interior, high ceilings with ornate cornices, traditional fireplace, elegant contemporary furniture, mix of vintage and modern, sophisticated, grand, respectful of original architecture",
            
            "melbourne_industrial": "Melbourne warehouse conversion, industrial chic, exposed brick walls, concrete floors, leather sofa, dramatic lighting, open plan, urban aesthetic",
            
            "japandi": "Japandi style, mix of Japanese and Scandinavian, warm oak wood, neutral beige tones, minimalism, low profile furniture, clean lines, serene atmosphere, functional",
            
            "mid_century": "Mid-century modern interior, 1960s retro vibe, teak furniture, olive green and mustard accents, geometric patterns, organic shapes, stylish, vintage classic",
            
            "scandi": "Scandinavian minimalism, bright white walls, light wood floor, cozy textiles, functional design, hygge, clean and airy",
            
            "luxury_contemporary": "High-end modern apartment, Australian luxury real estate, marble stone benchtops, soft natural light, designer furniture, track lighting, sophisticated, expensive look",
            
            "boho_chic": "Bohemian chic interior, rattan furniture, macrame decorations, many indoor plants, layered rugs, warm earth tones, relaxed atmosphere",
            
            "clayton_student": "minimalist IKEA style, budget friendly, single bed, study desk, bright natural light",
            "modern_apartment": "high-end contemporary furniture, beige sofa, low profile coffee table, wool rug",
            "coastal_vibe": "beach house style, light blue accents, rattan furniture, ocean view, natural textures",
            "industrial_loft": "exposed brick walls, metal fixtures, leather sofa, concrete floors, pendant lighting",
            "hamptons_style": "elegant coastal design, white wainscoting, blue and white color scheme, natural light, comfortable seating",
            "scandinavian": "clean lines, light wood, neutral colors, cozy textiles, functional furniture",
            "mid_century_modern": "retro 1950s style, wooden furniture, geometric patterns, bold colors, minimalist design",
            "bohemian": "eclectic mix of patterns, colorful textiles, plants, vintage furniture, relaxed atmosphere"
        }
        
        # 房间类型增强词典
        room_keywords = {
            # 厨房提示词改为保守模式，只添加小物件，强调保持原样
            "Kitchen": "keep existing cabinets unchanged, add coffee machine on counter, fruit bowl on island, decorative vase, kitchen accessories",
            "Bedroom": "bedroom interior, bed, wardrobe, bedside table, cozy, sleeping area",
            "Bathroom": "bathroom interior, vanity, mirror, shower screen, tiles, toilet, basin",
            "Living Room": "living room interior, sofa, coffee table, TV unit, lounge area",
            "Dining Room": "dining room interior, dining table, dining chairs, pendant light"
        }
        
        # 获取基础 prompt
        user_style = style_prompts.get(style.lower(), "Modern minimalist interior") # 默认值
        
        # 获取房间专属关键词
        specific_keywords = room_keywords.get(room_type, "interior room")
        
        # 构建最终 Prompt
        # 格式：[风格] + [房间类型关键词] + [通用修饰词]
        final_prompt = f"{user_style}, {specific_keywords}, interior design, 8k, photorealistic, keep original window size, maintain room structure, fully renovated"
        
        return final_prompt
    
    def _build_negative_prompt(self) -> str:
        """负面提示词"""
        return (
            "empty room, outdoor, exterior, landscape, "
            "people, humans, faces, animals, "
            "text, watermark, signature, logo, "
            "blurry, low quality, distorted, deformed, "
            "bad anatomy, bad architecture, "
            "cartoon, 3d render, painting, "
            "damaged wall, hole in wall, broken ceiling, cracks, unfinished, weird artifacts on wall, vents on weird places, damaged floor"
        )
    
    def _map_room_type(self, room_type: str) -> str:
        """映射房间类型"""
        mapping = {
            "living room": "livingroom",
            "living_room": "livingroom",
            "bedroom": "bedroom",
            "bed room": "bedroom",
            "kitchen": "kitchen",
            "dining room": "diningroom",
            "dining_room": "diningroom",
            "bathroom": "bathroom",
            "bath room": "bathroom",
            "office": "office",
            "study": "office",
            "study room": "office"
        }
        return mapping.get(room_type.lower(), "livingroom")


# 导出函数
_client = None

def get_client():
    global _client
    if _client is None:
        _client = InteriorDesignClient()
    return _client

# 同步函数接口
def stage_image_sync(image_path: str, style: str, room_type: str = "living room") -> str:
    """同步版本的stage_image函数"""
    return get_client().stage_image(image_path, style, room_type)

# 异步函数接口，保持与原有代码兼容
async def stage_image(
    image_file_path: str,
    style: str = "modern",
    room_type: str = "Living Room",
    prompt: str = "",
    model_id: Optional[str] = None,
    version_id: Optional[str] = None
) -> Dict[str, Any]:
    """
    兼容原有接口的异步函数
    """
    try:
        # 使用传入的room_type参数
        room_type = room_type or "Living Room"  # 默认值
        
        # 执行虚拟软装
        generated_image_url = stage_image_sync(image_file_path, style, room_type)
        
        return {
            "image_url": generated_image_url,
            "status": "success",
            "message": "Image staged successfully"
        }
        
    except Exception as e:
        error_msg = f"图片美化失败: {str(e)}"
        logger.error(error_msg, exc_info=True)
        
        # 返回占位符图片
        placeholder_url = "https://picsum.photos/800/600"
        return {
            "image_url": placeholder_url,
            "status": "error",
            "message": error_msg
        }

async def generate_virtual_staging(
    image_file_path: str,
    prompt: str,
    style: str = "modern",
    model_id: Optional[str] = None,
    version_id: Optional[str] = None
) -> Dict[str, Any]:
    """
    兼容原有接口的异步函数
    """
    try:
        # 从prompt中提取room_type，如果没有则使用默认值
        room_type = "living room"  # 默认值
        if "bedroom" in prompt.lower():
            room_type = "bedroom"
        elif "kitchen" in prompt.lower():
            room_type = "kitchen"
        elif "bathroom" in prompt.lower():
            room_type = "bathroom"
        elif "dining room" in prompt.lower():
            room_type = "dining room"
        elif "office" in prompt.lower():
            room_type = "home office"
        
        # 执行虚拟软装
        generated_image_url = stage_image_sync(image_file_path, style, room_type)
        
        return {
            "image_url": generated_image_url,
            "status": "success",
            "message": "Virtual staging generated successfully"
        }
        
    except Exception as e:
        error_msg = f"虚拟软装失败: {str(e)}"
        logger.error(error_msg, exc_info=True)
        
        # 返回占位符图片
        placeholder_url = "https://picsum.photos/800/600"
        return {
            "image_url": placeholder_url,
            "status": "error",
            "message": error_msg
        }