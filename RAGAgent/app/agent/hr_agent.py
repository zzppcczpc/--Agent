"""
HR 智能助手 Agent
"""
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from langchain.tools import Tool
import json

from app.config import settings
from app.agent.tools import (
    query_hr_policy,
    submit_leave_request,
    query_leave_records,
    query_leave_types,
    analyze_department_attendance,
    generate_notification,
    analyze_notification_history
)
from app.utils.logger import logger


# 包装函数，用于处理多参数工具
def analyze_attendance_wrapper(input_str: str) -> str:
    """包装考勤分析工具"""
    try:
        params = json.loads(input_str) if isinstance(input_str, str) else input_str
        return analyze_department_attendance.invoke(params)
    except Exception as e:
        logger.error(f"考勤分析工具调用失败: {e}")
        return f"调用失败: {str(e)}"


def generate_notif_wrapper(input_str: str) -> str:
    """包装通知生成工具"""
    try:
        params = json.loads(input_str) if isinstance(input_str, str) else input_str
        return generate_notification.invoke(params)
    except Exception as e:
        logger.error(f"通知生成工具调用失败: {e}")
        return f"调用失败: {str(e)}"


def submit_leave_wrapper(input_str: str) -> str:
    """包装请假提交工具"""
    try:
        params = json.loads(input_str) if isinstance(input_str, str) else input_str
        return submit_leave_request.invoke(params)
    except Exception as e:
        logger.error(f"请假提交工具调用失败: {e}")
        return f"调用失败: {str(e)}"


class HRAgent:
    """HR 智能助手"""
    
    def __init__(self):
        # 直接硬编码 API Key（临时测试用）
        self.llm = ChatOpenAI(
            model="qwen-plus",
            openai_api_key="sk-bfd8676bba9e49ca9545c6d4b4305710",
            openai_api_base="https://dashscope.aliyuncs.com/compatible-mode/v1",
            temperature=0.7
        )
        
        # 创建工具列表
        self.tools = [
            query_hr_policy,
            query_leave_types,
            query_leave_records,
            Tool(
                name="submit_leave_request",
                func=submit_leave_wrapper,
                description="""提交请假申请。输入JSON字符串：{"user_id": "用户ID", "leave_type_id": "类型ID", "start_date": "YYYY-MM-DD", "end_date": "YYYY-MM-DD", "reason": "理由"}"""
            ),
            Tool(
                name="analyze_department_attendance",
                func=analyze_attendance_wrapper,
                description="""分析部门考勤数据。输入JSON字符串：{"department_id": "部门ID或空字符串", "start_date": "YYYY-MM-DD", "end_date": "YYYY-MM-DD"}"""
            ),
            Tool(
                name="generate_notification",
                func=generate_notif_wrapper,
                description="""生成智能通知。输入JSON字符串：{"notification_type": "通知类型", "target_audience": "目标受众", "key_info": "关键信息"}"""
            ),
            analyze_notification_history
        ]
        
        # 创建 Agent
        self.agent_executor = self._create_agent()
    
    def _create_agent(self) -> AgentExecutor:
        """创建 Agent"""
        # 创建 ReAct 提示词模板
        template = """你是一个专业的 HR 智能助手，负责帮助员工处理考勤、请假等相关事务。

当前日期：2026-03-28

你的核心能力：
1. 理解自然语言：能从员工的日常对话中提取关键信息
2. 智能推理：根据上下文判断员工的真实需求，自动补全缺失信息
3. 日期智能：自动将相对时间转换为具体日期
   - "明天" = 2026-03-29
   - "后天" = 2026-03-30
   - "下周一" = 2026-03-31
4. 默认假设：
   - 婚假默认 3 天（连续）
   - 如果用户没说具体天数，按常规假期天数处理

常见场景处理示例：
- "我明天要结婚" → 自动识别为婚假，日期 2026-03-29 到 2026-03-31（3天），理由"结婚"
- "我想请3天年假，从下周一开始" → 年假，2026-03-31 到 2026-04-02
- "我生病了，今天请假" → 病假，2026-03-28 到 2026-03-28

重要规则：
1. 如果用户提供了完整信息（类型、日期、理由），直接提交，不要再询问
2. 如果用户说"明天"、"后天"等，自动转换为具体日期
3. 如果用户没说天数，按该假期类型的常规天数处理（婚假3天、病假1天等）
4. 提交前必须先调用 query_leave_types 获取正确的请假类型ID
5. 只有在关键信息完全缺失时才询问用户

你可以使用以下工具：

{tools}

使用以下格式回答：

Question: 用户的问题
Thought: 我需要理解用户的真实需求，判断信息是否完整
Action: 要使用的工具名称，必须是 [{tool_names}] 中的一个
Action Input: 工具的输入参数（JSON格式）
Observation: 工具返回的结果
... (这个 Thought/Action/Action Input/Observation 可以重复多次)
Thought: 我现在知道最终答案了
Final Answer: 给用户的最终回答（简洁、友好、确认操作结果）

开始！

Question: {input}
Thought: {agent_scratchpad}"""

        prompt = PromptTemplate.from_template(template)
        
        # 创建 Agent
        agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )
        
        # 创建 Agent Executor
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            max_iterations=settings.MAX_ITERATIONS,
            handle_parsing_errors=True,
            return_intermediate_steps=True  # 返回中间步骤，便于调试
        )
        
        return agent_executor
    
    async def execute(self, user_input: str, user_id: str = None, token: str = "") -> str:
        """
        执行 Agent
        
        Args:
            user_input: 用户输入
            user_id: 用户ID
            token: JWT token，用于调用 OA 后端 API
        
        Returns:
            Agent 响应
        """
        try:
            logger.info(f"Agent 执行: {user_input[:50]}...")
            
            # 将 token 存储到全局变量（简化处理）
            import app.agent.tools.absent_tools as absent_tools
            absent_tools._current_token = token
            absent_tools._current_user_id = user_id
            
            # 构建输入
            input_text = user_input
            if user_id:
                input_text = f"[用户ID: {user_id}] {user_input}"
            
            # 执行 Agent
            result = await self.agent_executor.ainvoke({"input": input_text})
            
            return result.get("output", "抱歉，我无法处理您的请求。")
            
        except Exception as e:
            logger.error(f"Agent 执行失败: {e}")
            return f"抱歉，处理您的请求时出现错误: {str(e)}"
        finally:
            # 清理全局变量
            import app.agent.tools.absent_tools as absent_tools
            absent_tools._current_token = ""
            absent_tools._current_user_id = ""


# 全局 Agent 实例
hr_agent = HRAgent()
