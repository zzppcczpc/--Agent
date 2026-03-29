"""
智能助手 API
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.agent.hr_agent import hr_agent
from app.utils.logger import logger

router = APIRouter(prefix="/api/ai", tags=["智能助手"])


class AssistantRequest(BaseModel):
    """助手请求"""
    user_id: str
    message: str
    token: str = ""  # JWT token，用于调用 OA 后端 API


class AssistantResponse(BaseModel):
    """助手响应"""
    response: str


@router.post("/assistant", response_model=AssistantResponse)
async def assistant(request: AssistantRequest):
    """
    智能助手（Agent）
    
    处理复杂的任务，如请假申请、考勤分析、通知生成等
    """
    try:
        logger.info(f"收到助手请求: user_id={request.user_id}, message={request.message}")
        
        # 调用 Agent，传递 token
        response = await hr_agent.execute(request.message, request.user_id, request.token)
        
        return AssistantResponse(response=response)
        
    except Exception as e:
        logger.error(f"助手请求处理失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))
