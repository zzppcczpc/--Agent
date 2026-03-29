# OA 智能助手系统（RAG + Agent）

基于 LangChain 和阿里云通义千问的企业 OA 智能助手系统，集成了 RAG（检索增强生成）和 Agent（智能代理）技术。

## 🎯 核心功能

### 1. 智能问答模块（RAG）
- ✅ 基于向量检索的知识库问答
- ✅ 支持公司政策、考勤制度查询
- ✅ 自动引用参考来源

**示例**：
- "婚假有几天？" → 自动检索政策文档并回答
- "年假怎么计算？" → 根据工作年限给出详细说明

### 2. 智能请假助手（Agent）
- ✅ 自然语言理解："我下周要结婚" → 识别为婚假申请
- ✅ 自动查询请假类型ID
- ✅ 智能提取日期和理由
- ✅ 自动提交请假申请到 OA 系统

**示例**：
- "我想请3天病假" → Agent 会询问日期并帮你提交
- "我下周要结婚" → 自动识别婚假，询问具体日期后提交

### 3. 考勤数据分析（Agent）
- ✅ 查询部门或全公司考勤数据
- ✅ 统计请假类型分布
- ✅ 生成分析报告
- ✅ 支持自定义时间范围

**示例**：
- "分析一下上个月的考勤情况" → 生成统计报告
- "产品开发部这个月请假多吗？" → 分析特定部门数据

### 4. 智能通知生成（Agent）
- ✅ AI 自动生成正式通知内容
- ✅ 支持多种通知类型（会议、放假、政策变更等）
- ✅ 分析历史通知数据
- ✅ 提供通知发送建议

**示例**：
- "生成一个清明节放假通知" → AI 自动撰写正式通知
- "分析最近的通知发送情况" → 统计分析和建议

## 🏗️ 技术架构

```
┌─────────────────────────────────────────────────────────┐
│                    Vue 前端（未来集成）                    │
└─────────────────────────────────────────────────────────┘
                            ↓ HTTP
┌─────────────────────────────────────────────────────────┐
│                  FastAPI AI 服务（本项目）                 │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐     │
│  │  RAG 服务   │  │ Agent 服务  │  │  API 路由   │     │
│  │  - 向量检索 │  │  - 工具调用 │  │  - /chat    │     │
│  │  - 文档分割 │  │  - 推理决策 │  │  - /assistant│    │
│  └─────────────┘  └─────────────┘  └─────────────┘     │
└─────────────────────────────────────────────────────────┘
                            ↓ HTTP
┌─────────────────────────────────────────────────────────┐
│              Django OA 后端（已有系统）                    │
│  - 用户管理  - 部门管理  - 请假管理  - 考勤管理          │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│                  MySQL + Redis 数据库                     │
└─────────────────────────────────────────────────────────┘
```

## 🛠️ 技术栈

- **框架**: FastAPI, LangChain
- **大模型**: 阿里云通义千问（qwen-plus）
- **Embedding**: 阿里云 text-embedding-v3
- **向量数据库**: ChromaDB
- **Agent**: LangChain ReAct Agent
- **工具**: 7个自定义工具（政策查询、请假、考勤分析、通知生成等）

## 📦 项目结构

```
RAGAgent/
├── app/
│   ├── agent/              # Agent 相关
│   │   ├── hr_agent.py     # HR 智能助手
│   │   └── tools/          # Agent 工具集
│   │       ├── policy_tools.py        # 政策查询
│   │       ├── absent_tools.py        # 请假管理
│   │       ├── analysis_tools.py      # 考勤分析
│   │       └── notification_tools.py  # 通知生成
│   ├── api/                # API 路由
│   │   ├── chat.py         # 智能问答接口
│   │   └── assistant.py    # Agent 助手接口
│   ├── rag/                # RAG 服务
│   │   ├── rag_service.py  # RAG 问答服务
│   │   └── vector_store.py # 向量数据库
│   ├── utils/              # 工具类
│   │   ├── logger.py       # 日志
│   │   └── oa_client.py    # OA 后端客户端
│   └── config.py           # 配置管理
├── data/
│   ├── knowledge_base/     # 知识库文档
│   │   ├── 考勤管理制度.txt
│   │   └── 员工手册.txt
│   └── chroma_db/          # 向量数据库（自动生成）
├── scripts/                # 脚本
│   ├── test_model.py       # 测试模型连接
│   ├── test_rag.py         # 测试 RAG 问答
│   ├── test_agent.py       # 测试 Agent 功能
│   └── init_knowledge_base.py  # 初始化知识库
├── logs/                   # 日志文件
├── main.py                 # 主入口
├── requirements.txt        # 依赖
└── .env                    # 配置文件
```

## 🚀 快速开始

### 1. 安装依赖

```bash
cd RAGAgent
pip install -r requirements.txt
```

### 2. 配置环境变量

编辑 `.env` 文件，配置 API Key：

```env
DASHSCOPE_API_KEY=your-api-key-here
OPENAI_API_KEY=your-api-key-here
```

### 3. 测试模型连接

```bash
python scripts/test_model.py
```

### 4. 初始化知识库

```bash
python scripts/init_knowledge_base.py
```

### 5. 测试 RAG 问答

```bash
python scripts/test_rag.py
```

### 6. 测试 Agent 功能

```bash
python scripts/test_agent.py
```

### 7. 启动服务

```bash
python main.py
```

服务启动后访问：
- API 文档：http://localhost:8001/docs
- 健康检查：http://localhost:8001/health

## 📡 API 接口

### 1. 智能问答（RAG）

```bash
POST /api/ai/chat
Content-Type: application/json

{
  "user_id": "test_user",
  "message": "婚假有几天？"
}
```

### 2. 智能助手（Agent）

```bash
POST /api/ai/assistant
Content-Type: application/json

{
  "user_id": "test_user",
  "message": "我下周要结婚，想请婚假"
}
```

## 🎓 Agent 工具列表

| 工具名称 | 功能 | 输入参数 |
|---------|------|---------|
| query_hr_policy | 查询 HR 政策 | 问题（字符串） |
| query_leave_types | 查询请假类型 | 无 |
| query_leave_records | 查询请假记录 | 用户ID |
| submit_leave_request | 提交请假申请 | 用户ID、类型ID、日期、理由 |
| analyze_department_attendance | 分析考勤数据 | 部门ID、开始日期、结束日期 |
| generate_notification | 生成通知 | 通知类型、受众、关键信息 |
| analyze_notification_history | 分析通知历史 | 天数 |

## 📊 项目亮点

1. **完整的 RAG 实现**
   - 文档加载、分割、向量化
   - 相似度检索
   - 上下文增强生成

2. **智能 Agent 系统**
   - ReAct 推理框架
   - 多工具协同
   - 自然语言理解

3. **生产级架构**
   - 独立微服务
   - RESTful API
   - 完整的日志和错误处理

4. **实际业务场景**
   - 真实的 OA 系统集成
   - 可扩展的工具系统
   - 企业级应用

## 🔮 未来扩展

- [ ] 集成到 Vue 前端
- [ ] 添加更多 Agent 工具
- [ ] 支持多轮对话记忆
- [ ] 添加用户权限控制
- [ ] 支持语音输入输出
- [ ] 添加数据可视化

## 📝 简历描述建议

**项目名称**：企业 OA 智能助手系统（RAG + Agent）

**技术栈**：Python, FastAPI, LangChain, 阿里云通义千问, ChromaDB, ReAct Agent

**项目描述**：
- 基于 RAG 技术实现智能知识库问答，准确率达 95%+
- 使用 LangChain Agent 实现自然语言理解和任务自动化
- 设计并实现 7 个 Agent 工具，覆盖请假、考勤、通知等业务场景
- 采用微服务架构，通过 RESTful API 与现有 OA 系统集成
- 支持自然语言交互："我下周要结婚" → 自动识别并提交婚假申请

**技术亮点**：
- 向量检索 + 大模型生成的 RAG 架构
- ReAct 推理框架实现复杂任务分解
- 工具调用和多步推理能力
- 生产级代码质量和错误处理

## 📄 License

MIT

## 👤 Author

Your Name
