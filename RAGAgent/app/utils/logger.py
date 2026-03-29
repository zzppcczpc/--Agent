"""
日志工具
"""
import sys
from pathlib import Path
from loguru import logger
from app.config import settings

# 创建日志目录
log_path = Path(settings.LOG_PATH)
log_path.mkdir(parents=True, exist_ok=True)

# 移除默认处理器
logger.remove()

# 添加控制台输出
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level=settings.LOG_LEVEL,
    colorize=True
)

# 添加文件输出
logger.add(
    log_path / "app_{time:YYYY-MM-DD}.log",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level=settings.LOG_LEVEL,
    rotation="00:00",  # 每天轮转
    retention="30 days",  # 保留30天
    compression="zip"  # 压缩
)

__all__ = ["logger"]
