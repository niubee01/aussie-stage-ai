"""
Prompt 生成模块
根据用户输入和房间分割结果生成高质量的 AI 提示词
"""
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

def generate_prompt(
    room_type: str,
    style: str,
    budget: Optional[str] = None,
    additional_requirements: Optional[str] = None,
    segmentation_data: Optional[Dict[str, Any]] = None
) -> str:
    """
    生成虚拟软装的 AI 提示词
    
    Args:
        room_type: 房间类型 (living, bedroom, kitchen, etc.)
        style: 装修风格 (modern, minimalist, industrial, etc.)
        budget: 预算范围 (low, medium, high)
        additional_requirements: 额外要求
        segmentation_data: 分割结果数据
        
    Returns:
        生成的 Prompt 字符串
    """
    try:
        logger.info(f"生成 Prompt: 房间类型={room_type}, 风格={style}, 预算={budget}")
        
        # 基础 Prompt 模板
        base_prompt = f"""
You are a professional interior designer. Transform this empty {room_type} into a beautifully staged space with {style} style furniture and decor.

IMPORTANT: This is for the Australian rental market, so keep the design practical, appealing to a wide range of potential tenants, and optimized for property listings.

"""
        
        # 添加预算相关提示
        if budget:
            budget_descriptions = {
                "low": "Budget-friendly furniture and decor. Focus on essential items that are affordable but still stylish.",
                "medium": "Mid-range furniture and decor. A good balance of quality and affordability.",
                "high": "High-end, premium furniture and decor. Luxury items that will impress potential tenants."
            }
            base_prompt += f"\nBudget: {budget_descriptions.get(budget, budget_descriptions['medium'])}"
        
        # 添加房间结构相关提示（从分割结果）
        if segmentation_data and segmentation_data.get('room_structure'):
            room_structure = segmentation_data['room_structure']
            base_prompt += "\n\nRoom Structure:"
            # 这里可以根据实际的分割结果格式添加具体信息
            # 例如：房间大小、窗户位置、门的位置等
            if room_structure.get('size'):
                base_prompt += f"\n- Size: {room_structure['size']}"
            if room_structure.get('windows'):
                base_prompt += f"\n- Windows: {room_structure['windows']}"
            if room_structure.get('doors'):
                base_prompt += f"\n- Doors: {room_structure['doors']}"
        
        # 添加具体的风格指南
        style_guides = {
            "modern": """
Style Guide - Modern:
- Clean lines and minimalist design
- Neutral color palette with occasional bold accents
- Sleek furniture with smooth surfaces
- Abundant natural light
- Simple, uncluttered spaces
- Contemporary art and decor
- High-quality materials like glass, metal, and leather
""",
            "minimalist": """
Style Guide - Minimalist:
- Extreme simplicity and functionality
- Neutral color palette (whites, grays, blacks)
- Clean, uncluttered spaces
- Multifunctional furniture
- Natural elements like wood and plants
- Ample white space
- Subtle textures
""",
            "industrial": """
Style Guide - Industrial:
- Raw, exposed elements (brick, concrete, metal)
- Neutral color palette with dark accents
- Vintage or reclaimed furniture
- Edison bulbs and industrial lighting
- Open floor plans
- Rustic textures
- Minimalist approach with industrial touches
""",
            "scandinavian": """
Style Guide - Scandinavian:
- Light, bright, and airy spaces
- Neutral color palette with pops of color
- Natural materials (wood, leather, wool)
- Simple, functional furniture
- Cozy elements (rugs, blankets, pillows)
- Abundant natural light
- Plants and greenery
""",
            "coastal": """
Style Guide - Coastal:
- Light, breezy, and fresh feel
- Color palette inspired by the ocean (blues, whites, sandy beiges)
- Natural materials (rattan, wicker, jute)
- Casual, comfortable furniture
- Nautical accents and decor
- Light, sheer fabrics
- Abundant natural light
"""
        }
        
        # 添加风格指南
        base_prompt += style_guides.get(style.lower(), style_guides['modern'])
        
        # 添加额外要求
        if additional_requirements:
            base_prompt += f"\n\nAdditional Requirements: {additional_requirements}"
        
        # 添加技术要求
        technical_requirements = """
Technical Requirements:
- Maintain the original room layout and proportions
- Ensure furniture fits well within the space
- Create a cohesive and balanced design
- Use high-quality, photorealistic rendering
- Pay attention to lighting and shadows
- Make the space look inviting and livable
- Optimize for property listing photos
"""
        
        base_prompt += technical_requirements
        
        # 添加结尾指令
        base_prompt += """
\nPlease create a detailed, high-quality virtual staging that would appeal to potential renters in Australia.
"""
        
        logger.info("Prompt 生成完成")
        return base_prompt
        
    except Exception as e:
        logger.error(f"Prompt 生成失败: {str(e)}", exc_info=True)
        # 如果生成失败，返回一个默认的 Prompt
        return f"Transform this empty {room_type} into a beautifully staged space with {style} style furniture and decor for the Australian rental market."