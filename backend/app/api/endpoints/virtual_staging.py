"""
虚拟软装API端点
"""
from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Request
from fastapi.responses import JSONResponse
from typing import Optional
import os
import tempfile
import logging
from app.modules.segmentation.image_segmentation import segment_room
from app.modules.prompt.prompt_generator import generate_prompt
from app.modules.ai.api_client import generate_virtual_staging, stage_image
from app.config import settings
from slowapi import Limiter
from slowapi.util import get_remote_address

# 创建限流器
limiter = Limiter(key_func=get_remote_address)

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/stage_image")
@limiter.limit("10/second")  # 限制每秒最多10次请求
async def stage_image_endpoint(
    request: Request,
    file: UploadFile = File(..., description="空房间图片"),
    style: str = Form(..., description="风格参数"),
    room_type: str = Form("Living Room", description="房间类型")
):
    """
    图片场景生成接口
    接收前端上传的图片文件和风格参数，调用 Replicate 的 flux-fill 模型生成虚拟软装效果
    """
    try:
        # 验证文件类型
        logger.info(f"文件信息 - 文件名: {file.filename}, Content-Type: {file.content_type}")
        if file.content_type is None or not file.content_type.startswith("image/"):
            # 如果content_type为空，尝试通过文件扩展名判断
            ext = os.path.splitext(file.filename)[1].lower()
            logger.info(f"Content-Type 为空或不是图片类型，尝试通过扩展名判断: {ext}")
            allowed_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp']
            if ext not in allowed_extensions:
                logger.warning(f"文件扩展名 {ext} 不在允许的列表中: {allowed_extensions}")
                raise HTTPException(status_code=400, detail="只支持图片文件")
            # 如果扩展名有效，继续处理
            logger.info(f"使用文件扩展名 {ext} 判断为图片文件，继续处理")
        else:
            logger.info(f"通过 Content-Type {file.content_type} 判断为图片文件")
        
        # 保存上传的图片到临时文件
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as temp_file:
            contents = await file.read()
            temp_file.write(contents)
            temp_file_path = temp_file.name
        
        try:
            # 调用 AI API 生成虚拟软装
            logger.info("调用 AI API 生成虚拟软装...")
            result = await stage_image(
                image_file_path=temp_file_path,
                style=style,
                room_type=room_type
            )
            
            # 返回结果
            return JSONResponse(
                status_code=200,
                content={
                    "message": "虚拟软装生成成功",
                    "image_url": result.get("image_url", ""),
                    "style": style
                }
            )
            
        finally:
            # 清理临时文件
            if os.path.exists(temp_file_path):
                os.unlink(temp_file_path)
                
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"虚拟软装处理失败: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"处理失败: {str(e)}")

@router.post("/virtual_staging")
@limiter.limit("10/second")  # 限制每秒最多10次请求
async def virtual_staging_endpoint(
    request: Request,
    file: UploadFile = File(..., description="空房间图片"),
    room_type: str = Form(..., description="房间类型 (living, bedroom, kitchen, etc.)"),
    style: str = Form(..., description="装修风格 (modern, minimalist, industrial, etc.)"),
    budget: Optional[str] = Form(None, description="预算范围 (low, medium, high)"),
    additional_requirements: Optional[str] = Form(None, description="额外要求")
):
    """
    虚拟软装API端点
    接收空房间图片，生成虚拟软装效果
    """
    try:
        # 验证文件类型
        logger.info(f"文件信息 - 文件名: {file.filename}, Content-Type: {file.content_type}")
        if file.content_type is None or not file.content_type.startswith("image/"):
            # 如果content_type为空，尝试通过文件扩展名判断
            ext = os.path.splitext(file.filename)[1].lower()
            logger.info(f"Content-Type 为空或不是图片类型，尝试通过扩展名判断: {ext}")
            allowed_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp']
            if ext not in allowed_extensions:
                logger.warning(f"文件扩展名 {ext} 不在允许的列表中: {allowed_extensions}")
                raise HTTPException(status_code=400, detail="只支持图片文件")
            # 如果扩展名有效，继续处理
            logger.info(f"使用文件扩展名 {ext} 判断为图片文件，继续处理")
        else:
            logger.info(f"通过 Content-Type {file.content_type} 判断为图片文件")
        
        # 保存上传的图片到临时文件
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as temp_file:
            contents = await file.read()
            temp_file.write(contents)
            temp_file_path = temp_file.name
        
        try:
            # 1. 图片分割 - 提取房间结构
            logger.info("开始图片分割...")
            segmentation_result = await segment_room(temp_file_path)
            
            # 2. 生成Prompt
            logger.info("生成Prompt...")
            prompt = generate_prompt(
                room_type=room_type,
                style=style,
                budget=budget,
                additional_requirements=additional_requirements,
                segmentation_data=segmentation_result
            )
            
            # 3. 调用AI API生成虚拟软装
            logger.info("调用AI API生成虚拟软装...")
            print(f"【调试】前端传来的参数 - room_type: {room_type}")
            print(f"【调试】前端传来的参数 - style: {style}")
            print(f"【调试】前端传来的参数 - budget: {budget}")
            print(f"【调试】前端传来的参数 - additional_requirements: {additional_requirements}")
            print(f"【调试】生成的prompt: {prompt}")
            
            result = await generate_virtual_staging(
                image_file_path=temp_file_path,
                prompt=prompt,
                style=style  # 添加style参数传递
            )
            
            # 4. 返回结果
            return JSONResponse(
                status_code=200,
                content={
                    "message": "虚拟软装生成成功",
                    "data": result
                }
            )
            
        finally:
            # 清理临时文件
            if os.path.exists(temp_file_path):
                os.unlink(temp_file_path)
                
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"虚拟软装处理失败: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"处理失败: {str(e)}")