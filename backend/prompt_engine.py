"""
Prompt 构造器模块
用于生成 AI 模型所需的提示词
"""

# 澳洲专属风格映射
STYLE_MAPPING = {
    'clayton_student': 'minimalist IKEA style, budget friendly, single bed, study desk, bright natural light',
    'modern_apartment': 'high-end contemporary furniture, beige sofa, low profile coffee table, wool rug',
    'coastal_vibe': 'beach house style, light blue accents, rattan furniture, ocean view, natural textures',
    'industrial_loft': 'exposed brick walls, metal fixtures, leather sofa, concrete floors, pendant lighting',
    'hamptons_style': 'elegant coastal design, white wainscoting, blue and white color scheme, natural light, comfortable seating',
    'scandinavian': 'clean lines, light wood, neutral colors, cozy textiles, functional furniture',
    'mid_century_modern': 'retro 1950s style, wooden furniture, geometric patterns, bold colors, minimalist design',
    'bohemian': 'eclectic mix of patterns, colorful textiles, plants, vintage furniture, relaxed atmosphere'
}

# 房间类型增强词典
room_keywords = {
    "Kitchen": "kitchen interior, kitchen island, cabinets, stone benchtop, sink, tap, appliances, fridge space, cooking area",
    "Bedroom": "bedroom interior, bed, wardrobe, bedside table, cozy, sleeping area",
    "Bathroom": "bathroom interior, vanity, mirror, shower screen, tiles, toilet, basin",
    "Living Room": "living room interior, sofa, coffee table, TV unit, lounge area",
    "Dining Room": "dining room interior, dining table, dining chairs, pendant light"
}

def generate_prompt(room_type: str, style_key: str, lora_trigger_word: str = None) -> str:
    """
    生成提示词
    
    Args:
        room_type: 房间类型 (如 bedroom, living_room, etc.)
        style_key: 风格键值，对应 STYLE_MAPPING 中的键
        lora_trigger_word: LoRA 触发词（可选）
        
    Returns:
        生成的提示词
    """
    # 检查 style_key 是否存在于 STYLE_MAPPING 中
    if style_key not in STYLE_MAPPING:
        raise ValueError(f"Style key '{style_key}' not found in STYLE_MAPPING")
    
    # 获取基础风格描述
    user_style = STYLE_MAPPING[style_key]
    
    # 获取房间专属关键词
    specific_keywords = room_keywords.get(room_type, "interior room")
    
    # 构建最终 Prompt
    # 格式：[风格] + [房间类型关键词] + [通用修饰词]
    final_prompt = f"{user_style} style, {specific_keywords}, interior design, 8k, photorealistic, keep original window size, maintain room structure, fully renovated"
    
    return final_prompt

def generate_negative_prompt(room_type: str) -> str:
    """
    生成负向提示词
    
    Args:
        room_type: 房间类型
        
    Returns:
        负向提示词
    """
    # 基础负向提示词
    negative_prompt = "structural changes, window changes, new windows, removing doors, remodeling walls, fake window, window on wall, curtains on solid wall, extra windows, illusionary window, window frame on wall, lowres, blurry, ugly, deformed"
    
    # 如果是厨房，强制加强负向提示词，防止画椅子
    if room_type == "Kitchen":
        negative_prompt += ", dining chairs around island, sofa, bed, fabric, messy"
    
    return negative_prompt