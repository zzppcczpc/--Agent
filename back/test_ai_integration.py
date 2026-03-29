"""
测试 AI 集成
需要先启动 Django 和 FastAPI 服务
"""
import requests

# Django 后端地址
DJANGO_URL = "http://localhost:8000"

# 测试用户（使用小明的账号）
LOGIN_DATA = {
    "email": "xiaoming@test.com",
    "password": "111111"
}

def test_ai_integration():
    """测试 AI 集成"""
    
    # 1. 登录获取 token
    print("=" * 60)
    print("步骤 1: 登录获取 token")
    print("=" * 60)
    print(f"使用账号: {LOGIN_DATA['email']}")
    
    response = requests.post(f"{DJANGO_URL}/api/auth/login", json=LOGIN_DATA)
    if response.status_code != 200:
        print(f"❌ 登录失败: {response.text}")
        return
    
    token = response.json().get('token')
    print(f"✅ 登录成功，token: {token[:20]}...")
    
    headers = {
        "Authorization": f"JWT {token}"
    }
    
    # 2. 测试 AI 问答
    print("\n" + "=" * 60)
    print("步骤 2: 测试 AI 智能问答")
    print("=" * 60)
    
    chat_data = {
        "message": "婚假有几天？"
    }
    
    print(f"问题: {chat_data['message']}")
    response = requests.post(
        f"{DJANGO_URL}/api/ai/chat",
        json=chat_data,
        headers=headers
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ AI 问答成功")
        print(f"回答: {result.get('answer', 'N/A')[:300]}...")
    else:
        print(f"❌ AI 问答失败 ({response.status_code}): {response.text}")
    
    # 3. 测试 AI 助手
    print("\n" + "=" * 60)
    print("步骤 3: 测试 AI 智能助手（Agent）")
    print("=" * 60)
    
    assistant_data = {
        "message": "我下周要结婚，想请婚假"
    }
    
    print(f"问题: {assistant_data['message']}")
    response = requests.post(
        f"{DJANGO_URL}/api/ai/assistant",
        json=assistant_data,
        headers=headers,
        timeout=60
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ AI 助手成功")
        print(f"回答: {result.get('response', 'N/A')[:300]}...")
    else:
        print(f"❌ AI 助手失败 ({response.status_code}): {response.text}")
    
    # 4. 测试考勤分析
    print("\n" + "=" * 60)
    print("步骤 4: 测试考勤数据分析")
    print("=" * 60)
    
    analysis_data = {
        "message": "帮我分析一下2026年3月的考勤情况"
    }
    
    print(f"问题: {analysis_data['message']}")
    response = requests.post(
        f"{DJANGO_URL}/api/ai/assistant",
        json=analysis_data,
        headers=headers,
        timeout=60
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ 考勤分析成功")
        print(f"回答: {result.get('response', 'N/A')[:300]}...")
    else:
        print(f"❌ 考勤分析失败 ({response.status_code}): {response.text}")
    
    print("\n" + "=" * 60)
    print("测试完成！")
    print("=" * 60)


if __name__ == "__main__":
    print("开始测试 AI 集成...")
    print("请确保以下服务已启动：")
    print("1. Django 后端 (http://localhost:8000)")
    print("2. FastAPI AI 服务 (http://localhost:8001)")
    print()
    
    try:
        test_ai_integration()
    except requests.exceptions.ConnectionError as e:
        print(f"\n❌ 连接失败: {e}")
        print("请检查服务是否已启动")
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
