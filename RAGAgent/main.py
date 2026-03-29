"""
FastAPI 主入口
"""
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

from app.config import settings
from app.api import chat_router, assistant_router
from app.api.knowledge import router as knowledge_router
from app.models.schemas import HealthResponse
from app.utils.logger import logger

# 创建 FastAPI 应用
app = FastAPI(
    title="OA 智能助手 AI 服务",
    description="基于 RAG + Agent 的 OA 系统智能助手",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应该限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(chat_router)
app.include_router(assistant_router)
app.include_router(knowledge_router)


@app.get("/admin")
async def admin_page():
    """知识库管理页面"""
    admin_html = Path("admin/index.html")
    if admin_html.exists():
        return FileResponse(admin_html)
    return {"error": "管理页面不存在"}


@app.on_event("startup")
async def startup_event():
    """启动事件"""
    logger.info("=" * 50)
    logger.info("OA AI 服务启动中...")
    logger.info(f"模型: {settings.MODEL_NAME}")
    logger.info(f"向量数据库: {settings.CHROMA_DB_PATH}")
    logger.info(f"OA 后端: {settings.OA_BACKEND_URL}")
    logger.info("=" * 50)


@app.on_event("shutdown")
async def shutdown_event():
    """关闭事件"""
    logger.info("OA AI 服务关闭")


@app.get("/", response_model=HealthResponse)
async def root():
    """根路径 - 健康检查"""
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        services={
            "rag": "running",
            "agent": "running",
            "vector_db": "running"
        }
    )


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """健康检查"""
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        services={
            "rag": "running",
            "agent": "running",
            "vector_db": "running"
        }
    )


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower()
    )
