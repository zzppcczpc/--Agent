"""
智能问答 API
"""
from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ChatResponse
from app.rag.rag_service import rag_service
from app.utils.logger import logger
import uuid

router = APIRouter(prefix="/api/ai", tags=["智能问答"])


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    智能问答接口
    
    基于 RAG 技术，从知识库中检索相关信息并回答用户问题
    """
    try:
        logger.info(f"收到问答请求: user_id={request.user_id}, message={request.message[:50]}...")
        
        # 调用 RAG 服务
        answer, sources = await rag_service.answer_question(request.message)
        
        # 生成或使用会话ID
        session_id = request.session_id or str(uuid.uuid4())
        
        return ChatResponse(
            answer=answer,
            sources=sources,
            session_id=session_id,
            confidence=0.8  # 简化处理，实际可以计算置信度
        )
        
    except Exception as e:
        logger.error(f"问答请求处理失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))
