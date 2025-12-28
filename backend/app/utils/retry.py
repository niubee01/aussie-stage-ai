"""
工具模块
"""
import asyncio
import logging
from functools import wraps
from typing import Callable, Any, TypeVar, ParamSpec

logger = logging.getLogger(__name__)
P = ParamSpec('P')
R = TypeVar('R')

def retry_with_backoff(
    max_attempts: int = 3,
    delay_seconds: int = 2,
    backoff_factor: float = 2.0,
    retry_exceptions: tuple = (Exception,)
):
    """
    带退避策略的重试装饰器
    
    Args:
        max_attempts: 最大重试次数
        delay_seconds: 初始延迟时间（秒）
        backoff_factor: 退避因子
        retry_exceptions: 需要重试的异常类型
        
    Returns:
        装饰后的函数
    """
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @wraps(func)
        async def async_wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            attempts = 0
            current_delay = delay_seconds
            
            while attempts < max_attempts:
                try:
                    return await func(*args, **kwargs)
                except retry_exceptions as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        logger.error(f"达到最大重试次数 {max_attempts}，函数 {func.__name__} 执行失败")
                        raise
                    
                    logger.warning(
                        f"尝试 {attempts}/{max_attempts} 失败: {str(e)}. "
                        f"将在 {current_delay:.2f} 秒后重试..."
                    )
                    
                    await asyncio.sleep(current_delay)
                    current_delay *= backoff_factor
                    
        @wraps(func)
        def sync_wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            attempts = 0
            current_delay = delay_seconds
            
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except retry_exceptions as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        logger.error(f"达到最大重试次数 {max_attempts}，函数 {func.__name__} 执行失败")
                        raise
                    
                    logger.warning(
                        f"尝试 {attempts}/{max_attempts} 失败: {str(e)}. "
                        f"将在 {current_delay:.2f} 秒后重试..."
                    )
                    
                    import time
                    time.sleep(current_delay)
                    current_delay *= backoff_factor
                    
        if asyncio.iscoroutinefunction(func):
            return async_wrapper
        else:
            return sync_wrapper
            
    return decorator