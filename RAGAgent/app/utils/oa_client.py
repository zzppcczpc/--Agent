"""
OA 后端 API 客户端
用于调用 Django OA 系统的接口
"""
import httpx
from typing import Dict, List, Optional, Any
from app.config import settings
from app.utils.logger import logger


class OAClient:
    """OA 后端 API 客户端"""
    
    def __init__(self):
        self.base_url = settings.OA_BACKEND_URL
        self.timeout = 30.0
    
    async def _request(self, method: str, endpoint: str, **kwargs) -> Dict:
        """发送 HTTP 请求"""
        url = f"{self.base_url}{endpoint}"
        
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.request(method, url, **kwargs)
                response.raise_for_status()
                return response.json()
        except httpx.HTTPError as e:
            logger.error(f"OA API 请求失败: {e}")
            raise
    
    # ============ 请假相关 ============
    
    async def get_leave_types(self) -> List[Dict]:
        """获取请假类型列表"""
        return await self._request("GET", "/api/absent/type")
    
    async def get_user_leave_records(self, user_id: str, limit: int = 10) -> List[Dict]:
        """获取用户请假记录"""
        params = {"user_id": user_id, "limit": limit}
        return await self._request("GET", "/api/absent/absent", params=params)
    
    async def submit_leave_request(
        self,
        user_id: str,
        absent_type_id: int,
        start_date: str,
        end_date: str,
        request_content: str
    ) -> Dict:
        """提交请假申请"""
        data = {
            "absent_type_id": absent_type_id,
            "start_date": start_date,
            "end_date": end_date,
            "request_content": request_content
        }
        headers = {"Authorization": f"JWT {user_id}"}  # 简化处理，实际需要真实 token
        return await self._request("POST", "/api/absent/absent", json=data, headers=headers)
    
    # ============ 考勤数据分析 ============
    
    async def get_department_attendance(
        self,
        department_id: Optional[str],
        start_date: str,
        end_date: str
    ) -> List[Dict]:
        """获取部门考勤数据"""
        params = {
            "start_date": start_date,
            "end_date": end_date
        }
        if department_id:
            params["department_id"] = department_id
        
        return await self._request("GET", "/api/absent/absent", params=params)
    
    # ============ 部门和员工 ============
    
    async def get_departments(self) -> List[Dict]:
        """获取部门列表"""
        return await self._request("GET", "/api/staff/departments")
    
    async def get_user_info(self, user_id: str) -> Dict:
        """获取用户信息"""
        return await self._request("GET", f"/api/staff/staff/{user_id}")
    
    # ============ 通知相关 ============
    
    async def get_recent_notifications(self, limit: int = 10) -> List[Dict]:
        """获取最近的通知"""
        params = {"limit": limit}
        return await self._request("GET", "/api/inform/inform", params=params)


# 全局客户端实例
oa_client = OAClient()
