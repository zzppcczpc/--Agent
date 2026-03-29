from .policy_tools import query_hr_policy
from .absent_tools import (
    submit_leave_request,
    query_leave_records,
    query_leave_types
)
from .analysis_tools import analyze_department_attendance
from .notification_tools import (
    generate_notification,
    analyze_notification_history
)

# 导出函数版本（用于 StructuredTool）
async def query_hr_policy_func(question: str) -> str:
    """查询 HR 政策"""
    return await query_hr_policy.ainvoke({"question": question})

async def query_leave_types_func() -> str:
    """查询请假类型"""
    return await query_leave_types.ainvoke({})

async def query_leave_records_func(user_id: str) -> str:
    """查询请假记录"""
    return await query_leave_records.ainvoke({"user_id": user_id})

async def submit_leave_request_func(
    user_id: str,
    leave_type_id: str,
    start_date: str,
    end_date: str,
    reason: str
) -> str:
    """提交请假申请"""
    return await submit_leave_request.ainvoke({
        "user_id": user_id,
        "leave_type_id": int(leave_type_id),
        "start_date": start_date,
        "end_date": end_date,
        "reason": reason
    })

async def analyze_department_attendance_func(
    department_id: str,
    start_date: str,
    end_date: str
) -> str:
    """分析部门考勤"""
    return await analyze_department_attendance.ainvoke({
        "department_id": department_id if department_id else None,
        "start_date": start_date,
        "end_date": end_date
    })

async def generate_notification_func(
    notification_type: str,
    target_audience: str,
    key_info: str
) -> str:
    """生成智能通知"""
    return await generate_notification.ainvoke({
        "notification_type": notification_type,
        "target_audience": target_audience,
        "key_info": key_info
    })

async def analyze_notification_history_func(days: int = 30) -> str:
    """分析通知历史"""
    return await analyze_notification_history.ainvoke({"days": days})

__all__ = [
    "query_hr_policy",
    "submit_leave_request",
    "query_leave_records",
    "query_leave_types",
    "analyze_department_attendance",
    "generate_notification",
    "analyze_notification_history",
    "query_hr_policy_func",
    "query_leave_types_func",
    "query_leave_records_func",
    "submit_leave_request_func",
    "analyze_department_attendance_func",
    "generate_notification_func",
    "analyze_notification_history_func"
]
