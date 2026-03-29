"""
配置管理模块
"""
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """应用配置"""
    
    # AI 模型配置（阿里云百炼）
    DASHSCOPE_API_KEY: str = "sk-bfd8676bba9e49ca9545c6d4b4305710"
    OPENAI_API_KEY: str = "sk-bfd8676bba9e49ca9545c6d4b4305710"
    OPENAI_API_BASE: str = "https://dashscope.aliyuncs.com/compatible-mode/v1"
    MODEL_NAME: str = "qwen-plus"  # 或 qwen-max, qwen-turbo
    EMBEDDING_MODEL: str = "text-embedding-v3"  # 阿里云的 embedding 模型
    
    # 服务配置
    HOST: str = "0.0.0.0"
    PORT: int = 8001
    DEBUG: bool = True
    
    # OA 后端服务
    OA_BACKEND_URL: str = "http://localhost:8000"
    
    # 向量数据库配置
    CHROMA_DB_PATH: str = "./data/chroma_db"
    COLLECTION_NAME: str = "oa_knowledge_base"
    
    # 日志配置
    LOG_LEVEL: str = "INFO"
    LOG_PATH: str = "./logs"
    
    # RAG 配置
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50
    TOP_K: int = 3
    
    # Agent 配置
    MAX_ITERATIONS: int = 10
    AGENT_TIMEOUT: int = 60
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """获取配置单例"""
    return Settings()


# 全局配置实例
settings = get_settings()
