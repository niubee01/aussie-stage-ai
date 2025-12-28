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
    style_description = STYLE_MAPPING[style_key]
    
    # 处理 bedroom 特殊逻辑：将 sofa 替换为 bed
    if room_type == "bedroom":
        style_description = style_description.replace("sofa", "bed")
    
    # 构建最终提示词
    prompt = f"A beautifully staged {room_type} with {style_description}. Photorealistic rendering."
    
    # 如果提供了 LoRA 触发词，添加到提示词中
    if lora_trigger_word:
        prompt = f"{lora_trigger_word}, {prompt}"
    
    return prompt