"""
政策查询工具
"""
from langchain_core.tools import tool
import asyncio
from app.rag.rag_service import rag_service
from app.utils.logger import logger


@tool
def query_hr_policy(question: str) -> str:
    """
    查询公司 HR 政策和规章制度。
    
    Args:
        question: 员工的问题，例如"婚假有几天？"、"年假怎么计算？"
    
    Returns:
        相关政策内容和说明
    """
    logger.info(f"查询 HR 政策: {question}")
    
    try:
        # 在同步函数中调用异步函数
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        answer, sources = loop.run_until_complete(rag_service.answer_question(question))
        loop.close()
        
        # 格式化返回结果
        result = f"{answer}\n\n参考来源: {', '.join(sources)}"
        return result
        
    except Exception as e:
        logger.error(f"查询政策失败: {e}")
        return f"抱歉，查询政策时出现错误: {str(e)}"
