# 🚀 启动指南（阿里云百炼版本）

## 📋 前置条件

- Python 3.8+
- pip

## 🔧 安装步骤

### 1. 安装依赖

```bash
cd RAGAgent
pip install -r requirements.txt
```

如果安装速度慢，可以使用国内镜像：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 2. 验证配置

配置文件 `.env` 已经创建好，使用的是阿里云百炼 API：

```bash
# 查看配置
cat .env
```

配置说明：
- ✅ API Key: 已配置
- ✅ 模型: qwen-plus
- ✅ Embedding: text-embedding-v2

### 3. 测试模型连接

```bash
python scripts/test_model.py
```

如果看到 "所有测试通过！" 说明配置正确。

### 4. 初始化知识库

```bash
python scripts/init_knowledge_base.py
```

这会将 `data/knowledge_base/` 下的文档加载到向量数据库。

### 5. 测试 RAG 问答

```bash
python scripts/test_rag.py
```

测试几个问题，验证 RAG 功能正常。

### 6. 启动 FastAPI 服务

```bash
python main.py
```

看到以下输出说明启动成功：

```
INFO:     Uvicorn running on http://0.0.0.0:8001
```

## 🧪 测试 API

### 方法1：浏览器访问 Swagger UI

打开浏览器访问：http://localhost:8001/docs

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
```

### 方法3：使用 Python

```python
import requests

response = requests.post(
    "http://localhost:8001/api/ai/chat",
    json={
        "user_id": "test_user",
        "message": "年假怎么计算？"
    }
)

print(response.json())
```

## 📝 常见问题

### Q1: 安装依赖时报错

**问题**: `pip install` 失败

**解决**: 使用国内镜像源

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q2: 模型连接失败

**问题**: `test_model.py` 报错

**解决**: 
1. 检查网络连接
2. 确认 API Key 是否有效
3. 查看 `.env` 文件配置是否正确

### Q3: 向量数据库初始化失败

**问题**: `init_knowledge_base.py` 报错

**解决**:
1. 确保 `data/knowledge_base/` 目录存在
2. 确保目录下有文档文件
3. 检查文件格式（支持 PDF、TXT、MD）

### Q4: 启动服务时端口被占用

**问题**: `Address already in use`

**解决**: 修改 `.env` 文件中的 `PORT` 配置

```env
PORT=8002  # 改成其他端口
```

## 🎯 下一步

服务启动成功后，可以：

1. ✅ 测试智能问答功能
2. ✅ 添加更多知识库文档
3. ✅ 集成到 Django OA 系统
4. ✅ 在 Vue 前端添加 AI 聊天界面

## 📞 需要帮助？

如果遇到问题，可以：
1. 查看日志文件：`logs/app_*.log`
2. 检查配置文件：`.env`
3. 运行测试脚本：`python scripts/test_model.py`
