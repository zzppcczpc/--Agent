# 快速启动指南

## 1. 安装依赖

```bash
cd RAGAgent
pip install -r requirements.txt
```

## 2. 配置环境变量

已经为你配置好了阿里云百炼（通义千问）的 API：

```bash
# 查看配置文件
cat .env
```

配置说明：
- API Key: `sk-142f44ac27704ecbb182cdac8a336129`
- 模型: `qwen-plus` (平衡性能和成本)
- Embedding: `text-embedding-v2`

### 可选的模型

你可以在 `.env` 文件中修改 `MODEL_NAME` 来切换模型：

```env
# 快速模型（适合简单任务）
MODEL_NAME=qwen-turbo

# 平衡模型（推荐）
MODEL_NAME=qwen-plus

# 最强模型（适合复杂任务）
MODEL_NAME=qwen-max

# 支持深度思考的模型
MODEL_NAME=qwen3-max
```

## 3. 初始化知识库

```bash
python scripts/init_knowledge_base.py
```

这会将 `data/knowledge_base/` 目录下的所有文档加载到向量数据库中。

## 4. 启动服务

```bash
python main.py
```

服务将在 http://localhost:8001 启动

## 5. 测试 API

### 方法1：使用 Swagger UI

访问 http://localhost:8001/docs

### 方法2：使用 curl

```bash
# 健康检查
curl http://localhost:8001/health

# 智能问答
curl -X POST http://localhost:8001/api/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "test_user",
    "message": "婚假有几天？"
  }'

# 智能请假助手
curl -X POST http://localhost:8001/api/ai/assistant/leave \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "test_user",
    "message": "我下周要结婚，帮我请假"
  }'
```

### 方法3：使用 Python

```python
import requests

# 智能问答
response = requests.post(
    "http://localhost:8001/api/ai/chat",
    json={
        "user_id": "test_user",
        "message": "年假怎么计算？"
    }
)
print(response.json())
```

## 6. 添加新文档到知识库

1. 将文档（PDF、TXT、MD）放入 `data/knowledge_base/` 目录
2. 重新运行初始化脚本：

```bash
python scripts/init_knowledge_base.py
```

## 常见问题

### Q: 向量数据库在哪里？
A: 默认在 `data/chroma_db/` 目录

### Q: 如何更换模型？
A: 修改 `.env` 文件中的 `MODEL_NAME`

### Q: 如何查看日志？
A: 日志文件在 `logs/` 目录下

### Q: OA 后端还没启动怎么办？
A: 可以先测试智能问答功能，不需要 OA 后端。Agent 工具需要 OA 后端支持。

## 下一步

- 集成到 Django OA 系统
- 添加更多 Agent 工具
- 优化提示词
- 添加更多知识库文档
