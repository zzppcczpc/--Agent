"""
测试 RAG 问答功能
"""
import sys
import asyncio
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from app.rag.rag_service import rag_service
from app.utils.logger import logger


async def test_questions():
    """测试问答"""
    
    questions = [
        "婚假有几天？",
        "年假怎么计算？",
        "迟到15分钟怎么处理？",
        "产假有多少天？",
        "公司的工作时间是什么？"
    ]
    
    logger.info("=" * 50)
    logger.info("开始测试 RAG 问答功能")
    logger.info("=" * 50)
    
    for i, question in enumerate(questions, 1):
        logger.info(f"\n问题 {i}: {question}")
        print("-" * 50)
        
        try:
            answer, sources = await rag_service.answer_question(question)
            
            print(f"回答: {answer}")
            print(f"\n参考来源: {', '.join(sources)}")
            print("=" * 50)
            
        except Exception as e:
            logger.error(f"回答失败: {e}")
    
    logger.info("\n测试完成！")


if __name__ == "__main__":
    asyncio.run(test_questions())
