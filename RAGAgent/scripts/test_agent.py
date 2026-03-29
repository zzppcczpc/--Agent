"""
测试 Agent 功能
"""
import sys
import asyncio
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from app.agent.hr_agent import hr_agent
from app.utils.logger import logger


async def test_agent():
    """测试 Agent 各项功能"""
    
    test_cases = [
        {
            "name": "智能问答 - 查询政策",
            "input": "婚假有几天？",
            "user_id": "test_user"
        },
        {
            "name": "智能请假助手 - 自然语言理解",
            "input": "我下周要结婚，想请婚假",
            "user_id": "test_user"
        },
        {
            "name": "考勤数据分析",
            "input": "帮我分析一下2026年3月的考勤情况",
            "user_id": "test_user"
        },
        {
            "name": "智能通知生成",
            "input": "帮我生成一个清明节放假通知，4月4日到4月6日放假3天",
            "user_id": "test_user"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        logger.info("=" * 70)
        logger.info(f"测试 {i}: {test_case['name']}")
        logger.info("=" * 70)
        logger.info(f"用户输入: {test_case['input']}")
        logger.info("-" * 70)
        
        try:
            result = await hr_agent.execute(
                user_input=test_case['input'],
                user_id=test_case['user_id']
            )
            
            print(f"\nAgent 回复:\n{result}\n")
            logger.info(f"✓ 测试 {i} 完成")
            
        except Exception as e:
            logger.error(f"✗ 测试 {i} 失败: {e}")
        
        print("\n")
        await asyncio.sleep(2)  # 避免请求过快
    
    logger.info("=" * 70)
    logger.info("所有测试完成！")
    logger.info("=" * 70)


if __name__ == "__main__":
    asyncio.run(test_agent())
