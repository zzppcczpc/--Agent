"""
测试阿里云模型连接
"""
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from openai import OpenAI
from app.config import settings
from app.utils.logger import logger


def test_chat():
    """测试聊天功能"""
    logger.info("测试阿里云模型连接...")
    
    # 直接硬编码 API Key
    api_key = "sk-bfd8676bba9e49ca9545c6d4b4305710"
    base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1"
    model = "qwen-plus"
    
    logger.info(f"API Key: {api_key[:20]}...")
    logger.info(f"API Base: {base_url}")
    logger.info(f"Model: {model}")
    
    client = OpenAI(
        api_key=api_key,
        base_url=base_url,
    )
    
    messages = [{"role": "user", "content": "你好，请简单介绍一下你自己"}]
    
    logger.info("发送请求...")
    
    try:
        completion = client.chat.completions.create(
            model=model,
            messages=messages,
            stream=True
        )
        
        logger.info("收到响应：")
        print("\n" + "=" * 50)
        
        for chunk in completion:
            delta = chunk.choices[0].delta
            if hasattr(delta, "content") and delta.content:
                print(delta.content, end="", flush=True)
        
        print("\n" + "=" * 50)
        logger.info("✓ 模型连接测试成功！")
        
    except Exception as e:
        logger.error(f"✗ 模型连接测试失败: {e}")
        raise


def test_embedding():
    """测试 Embedding 功能"""
    logger.info("\n测试 Embedding 模型...")
    
    try:
        from langchain_community.embeddings import DashScopeEmbeddings
        
        # 直接硬编码 API Key
        api_key = "sk-bfd8676bba9e49ca9545c6d4b4305710"
        embedding_model = "text-embedding-v3"
        
        embeddings = DashScopeEmbeddings(
            model=embedding_model,
            dashscope_api_key=api_key
        )
        
        # 测试文本
        text = "这是一个测试文本"
        logger.info(f"测试文本: {text}")
        
        # 生成向量
        vector = embeddings.embed_query(text)
        
        logger.info(f"向量维度: {len(vector)}")
        logger.info(f"向量前5个值: {vector[:5]}")
        logger.info("✓ Embedding 测试成功！")
        
    except Exception as e:
        logger.error(f"✗ Embedding 测试失败: {e}")
        raise


if __name__ == "__main__":
    logger.info("=" * 50)
    logger.info("开始测试阿里云百炼 API")
    logger.info("=" * 50)
    
    # 测试聊天
    test_chat()
    
    # 测试 Embedding
    test_embedding()
    
    logger.info("\n" + "=" * 50)
    logger.info("所有测试通过！可以开始使用了。")
    logger.info("=" * 50)
