"""
API 数据模型
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import date


# ============ 通用模型 ============

class BaseResponse(BaseModel):
    """基础响应模型"""
    success: bool = True
    message: str = "操作成功"
    data: Optional[Any] = None


# ============ 聊天相关 ============

class ChatRequest(BaseModel):
    """聊天请求"""
    user_id: str = Field(..., description="用户ID")
    message: str = Field(..., description="用户消息")
    session_id: Optional[str] = Field(None, description="会话ID，用于多轮对话")


class ChatResponse(BaseModel):
    """聊天响应"""
    answer: str = Field(..., description="AI 回答")
    sources: List[str] = Field(default_factory=list, description="参考来源")
    session_id: str = Field(..., description="会话ID")
    confidence: float = Field(default=0.0, description="置信度 0-1")


# ============ 请假助手相关 ============

class LeaveAssistantRequest(BaseModel):
    """智能请假助手请求"""
    user_id: str = Field(..., description="用户ID")
    message: str = Field(..., description="用户消息，例如：我下周要结婚，帮我请假")


class LeaveAssistantResponse(BaseModel):
    """智能请假助手响应"""
    intent: str = Field(..., description="识别的意图：submit_leave/query_leave/query_policy")
    leave_type: Optional[str] = Field(None, description="请假类型：事假/病假/年假/婚假等")
    leave_type_id: Optional[int] = Field(None, description="请假类型ID")
    suggested_dates: Optional[Dict[str, str]] = Field(None, description="建议的日期")
    reason: Optional[str] = Field(None, description="请假理由")
    form_data: Optional[Dict[str, Any]] = Field(None, description="表单数据")
    confirmation_needed: bool = Field(True, description="是否需要用户确认")
    message: str = Field(..., description="给用户的提示信息")


# ============ 考勤分析相关 ============

class AttendanceAnalysisRequest(BaseModel):
    """考勤数据分析请求"""
    department_id: Optional[str] = Field(None, description="部门ID，为空则分析全公司")
    start_date: str = Field(..., description="开始日期 YYYY-MM-DD")
    end_date: str = Field(..., description="结束日期 YYYY-MM-DD")
    analysis_type: str = Field("summary", description="分析类型：summary/anomaly/trend")


class AttendanceAnalysisResponse(BaseModel):
    """考勤数据分析响应"""
    summary: str = Field(..., description="分析摘要")
    statistics: Dict[str, Any] = Field(default_factory=dict, description="统计数据")
    anomalies: List[Dict[str, Any]] = Field(default_factory=list, description="异常情况")
    visualization_data: Optional[Dict[str, Any]] = Field(None, description="可视化数据")
    recommendations: List[str] = Field(default_factory=list, description="建议")


# ============ 通知生成相关 ============

class NotificationGenerateRequest(BaseModel):
    """智能通知生成请求"""
    notification_type: str = Field(..., description="通知类型：holiday/meeting/policy/announcement")
    context: Dict[str, Any] = Field(..., description="上下文信息")
    target_departments: Optional[List[str]] = Field(None, description="目标部门")


class NotificationGenerateResponse(BaseModel):
    """智能通知生成响应"""
    title: str = Field(..., description="通知标题")
    content: str = Field(..., description="通知内容")
    suggested_departments: List[str] = Field(default_factory=list, description="建议发送的部门")
    is_public: bool = Field(False, description="是否公开")
    tags: List[str] = Field(default_factory=list, description="标签")


# ============ 健康检查 ============

class HealthResponse(BaseModel):
    """健康检查响应"""
    status: str = "healthy"
    version: str = "1.0.0"
    services: Dict[str, str] = Field(default_factory=dict)
