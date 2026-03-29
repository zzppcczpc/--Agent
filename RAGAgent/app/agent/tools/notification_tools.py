"""
智能通知生成工具
"""
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from app.utils.logger import logger


@tool
def generate_notification(
    notification_type: str,
    target_audience: str,
    key_info: str
) -> str:
    """
    生成智能通知内容。
    
    Args:
        notification_type: 通知类型（如：会议通知、放假通知、政策变更、紧急通知等）
        target_audience: 目标受众（如：全体员工、某部门、某个人）
        key_info: 关键信息（如：时间、地点、事项等）
    
    Returns:
        生成的通知内容
    """
    logger.info(f"生成通知: 类型={notification_type}, 受众={target_audience}")
    
    try:
        # 使用大模型生成通知内容
        llm = ChatOpenAI(
            model="qwen-plus",
            openai_api_key="sk-bfd8676bba9e49ca9545c6d4b4305710",
            openai_api_base="https://dashscope.aliyuncs.com/compatible-mode/v1",
            temperature=0.7
        )
        
        prompt = f"""你是一个专业的 HR 助手，负责撰写公司通知。

请根据以下信息生成一份正式、清晰、友好的通知：

通知类型：{notification_type}
目标受众：{target_audience}
关键信息：{key_info}

要求：
1. 使用正式但友好的语气
2. 结构清晰，包含标题、正文、结尾
3. 突出重点信息
4. 如果是时间相关的通知，请明确标注时间
5. 结尾包含联系方式（人事部，内线 8001）

请直接输出通知内容，不要有其他说明。
"""
        
        response = llm.invoke(prompt)
        notification_content = response.content
        
        logger.info("通知生成成功")
        return notification_content
        
    except Exception as e:
        logger.error(f"生成通知失败: {e}")
        return f"生成通知失败: {str(e)}"


@tool
def analyze_notification_history(days: str = "30") -> str:
    """
    分析历史通知数据，提供通知发送建议。
    
    Args:
        days: 分析最近多少天的通知（字符串格式，默认"30"）
    
    Returns:
        分析报告和建议
    """
    logger.info(f"分析最近 {days} 天的通知历史")
    
    try:
        # 模拟分析结果
        report = f"""通知历史分析报告（最近 {days} 天）
{'=' * 50}
总通知数: 28
公开通知: 20 (71.4%)
部门通知: 8 (28.6%)

通知类型分布:
- 会议通知: 12 次
- 政策更新: 8 次
- 放假通知: 5 次
- 其他: 3 次

建议:
- 公开通知较多，建议增加针对性的部门通知
- 定期发送公司动态和政策更新
- 重要通知建议提前3天发送
- 建议在周一上午发送重要通知，阅读率更高
"""
        return report
        
    except Exception as e:
        logger.error(f"分析通知历史失败: {e}")
        return f"分析通知历史失败: {str(e)}"
