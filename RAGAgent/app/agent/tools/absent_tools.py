"""
请假相关工具
"""
from langchain_core.tools import tool
from typing import Optional
import requests
from app.config import settings
from app.utils.logger import logger

# 全局变量，用于存储当前请求的 token 和 user_id
_current_token = ""
_current_user_id = ""


def _get_oa_backend_url():
    """获取 OA 后端 URL"""
    return getattr(settings, 'OA_BACKEND_URL', 'http://localhost:8000')


def _call_oa_api(method: str, endpoint: str, **kwargs):
    """调用 OA 后端 API（同步版本）"""
    url = f"{_get_oa_backend_url()}{endpoint}"
    headers = kwargs.pop('headers', {})
    
    # 添加认证头
    if _current_token:
        headers['Authorization'] = f'JWT {_current_token}'
    
    try:
        response = requests.request(method, url, headers=headers, timeout=30, **kwargs)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        # 打印详细错误信息
        error_detail = ""
        try:
            error_detail = response.json()
        except:
            error_detail = response.text
        logger.error(f"OA API 调用失败: {e}, 响应内容: {error_detail}")
        raise Exception(f"{e}, 详情: {error_detail}")
    except requests.exceptions.RequestException as e:
        logger.error(f"OA API 调用失败: {e}")
        raise


@tool
def query_leave_types(dummy: str = "") -> str:
    """
    查询所有可用的请假类型。
    
    Args:
        dummy: 占位参数，无需传值
    
    Returns:
        请假类型列表的字符串描述
    """
    logger.info("查询请假类型")
    
    try:
        # 调用 Django API
        types_data = _call_oa_api("GET", "/api/absent/type")
        
        # 格式化输出
        result = "可用的请假类型：\n"
        for t in types_data:
            result += f"- {t['name']} (ID: {t['id']})\n"
        
        logger.info(f"查询到 {len(types_data)} 种请假类型")
        return result
        
    except Exception as e:
        logger.error(f"查询请假类型失败: {e}")
        return f"查询请假类型失败: {str(e)}"


@tool
def query_leave_records(user_id: str) -> str:
    """
    查询用户的请假记录。
    
    Args:
        user_id: 用户ID
    
    Returns:
        请假记录的字符串描述
    """
    logger.info(f"查询用户 {user_id} 的请假记录")
    
    try:
        # 调用 Django API
        records = _call_oa_api("GET", "/api/absent/absent", params={"who": "my", "page": 1})
        
        # 格式化输出
        if not records.get('results'):
            return f"用户 {user_id} 暂无请假记录"
        
        result = f"用户 {user_id} 的最近请假记录：\n"
        for record in records['results'][:5]:  # 只显示最近5条
            absent_type = record.get('absent_type', {}).get('name', '未知类型')
            start_date = record.get('start_date', '')
            end_date = record.get('end_date', '')
            status_map = {1: '待审批', 2: '已批准', 3: '已拒绝'}
            status = status_map.get(record.get('status'), '未知状态')
            result += f"- {absent_type}: {start_date} 至 {end_date}, 状态: {status}\n"
        
        return result
        
    except Exception as e:
        logger.error(f"查询请假记录失败: {e}")
        return f"查询请假记录失败: {str(e)}"


@tool
def submit_leave_request(
    user_id: str,
    leave_type_id: str,
    start_date: str,
    end_date: str,
    reason: str
) -> str:
    """
    提交请假申请。
    
    Args:
        user_id: 用户ID
        leave_type_id: 请假类型ID（字符串格式，如 "4" 表示婚假）
        start_date: 开始日期，格式 YYYY-MM-DD
        end_date: 结束日期，格式 YYYY-MM-DD
        reason: 请假理由
    
    Returns:
        申请结果
    """
    logger.info(f"[提交请假] 用户 {user_id} 提交请假申请: {start_date} 至 {end_date}")
    logger.info(f"[提交请假] Token: {_current_token[:20]}..." if _current_token else "[提交请假] Token: 无")
    
    try:
        # 根据请假类型生成标题
        type_id = int(leave_type_id)
        type_names = {1: "事假", 2: "病假", 3: "年假", 4: "婚假", 5: "产假", 6: "陪产假", 7: "丧假", 8: "调休"}
        type_name = type_names.get(type_id, "请假")
        title = f"{type_name}申请"
        
        # 调用 Django API
        data = {
            "title": title,
            "absent_type_id": type_id,
            "start_date": start_date,
            "end_date": end_date,
            "request_content": reason
        }
        
        logger.info(f"[提交请假] 准备调用 API，数据: {data}")
        
        result_data = _call_oa_api("POST", "/api/absent/absent", json=data)
        
        logger.info(f"[提交请假] API 调用成功，返回: {result_data}")
        
        # 格式化输出
        absent_type = result_data.get('absent_type', {}).get('name', '未知类型')
        status_map = {1: '待审批', 2: '已批准', 3: '已拒绝'}
        status = status_map.get(result_data.get('status'), '未知状态')
        
        result = f"""✅ 请假申请提交成功！
- 申请ID: {result_data.get('id')}
- 标题: {result_data.get('title')}
- 请假类型: {absent_type}
- 日期: {start_date} 至 {end_date}
- 理由: {reason}
- 状态: {status}
"""
        return result
        
    except Exception as e:
        logger.error(f"[提交请假] 提交失败: {e}", exc_info=True)
        return f"❌ 提交请假申请失败: {str(e)}"


