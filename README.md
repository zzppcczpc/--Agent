# 智能 OA 办公系统

<div align="center">

[![Docker](https://img.shields.io/badge/Docker-20.10+-blue.svg)](https://www.docker.com/)
[![Python](https://img.shields.io/badge/Python-3.10+-green.svg)](https://www.python.org/)
[![Vue](https://img.shields.io/badge/Vue-3.x-brightgreen.svg)](https://vuejs.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

一个基于 AI 的现代化 OA 办公系统，集成 RAG 智能问答和 Agent 自动化功能

[功能特性](#功能特性) • [快速开始](#快速开始) • [技术栈](#技术栈) • [部署指南](#部署指南)

</div>

---

## 📋 目录

- [功能特性](#功能特性)
- [系统架构](#系统架构)
- [技术栈](#技术栈)
- [前置要求](#前置要求)
- [快速开始](#快速开始)
- [部署指南](#部署指南)
- [常用命令](#常用命令)
- [故障排查](#故障排查)
- [项目结构](#项目结构)
- [开发指南](#开发指南)
- [许可证](#许可证)

## ✨ 功能特性

### 核心功能
- 📊 **考勤管理** - 签到打卡、请假审批、加班管理
- 📝 **公告通知** - 系统公告发布与管理
- 👥 **组织架构** - 部门管理、员工管理
- 📄 **文档管理** - 文件上传、分类、权限控制

### AI 智能功能
- 🤖 **RAG 智能问答** - 基于知识库的智能问答系统
- 🎯 **Agent 自动化** - 自然语言理解并自动执行任务
- 📚 **知识库管理** - Web 界面管理企业知识文档
- 🔍 **向量检索** - 高效的语义搜索能力

### 技术亮点
- ✅ 完整的微服务架构
- ✅ Docker 容器化部署
- ✅ 前后端分离设计
- ✅ RESTful API 接口
- ✅ 实时任务调度（Celery）
- ✅ 向量数据库集成（ChromaDB）

## 🏗️ 系统架构

```
┌─────────────────────────────────────────────────────────┐
│                   Docker Compose 编排                    │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐             │
│  │  MySQL   │  │  Redis   │  │  Nginx   │             │
│  │  8.0     │  │  7.x     │  │  前端    │             │
│  │  :3306   │  │  :6379   │  │  :80     │             │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘             │
│       │             │              │                    │
│  ┌────┴─────────────┴──────────────┴─────┐             │
│  │         Django 后端服务                │             │
│  │         Python 3.12 + DRF              │             │
│  │         :8000                          │             │
│  └────────────────┬───────────────────────┘             │
│                   │                                      │
│  ┌────────────────┴───────────────────────┐             │
│  │      FastAPI AI 服务                   │             │
│  │      LangChain + 通义千问              │             │
│  │      :8001                             │             │
│  └────────────────────────────────────────┘             │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

## 🛠️ 技术栈

### 前端
- **框架**: Vue 3 + Vite
- **UI 组件**: Element Plus
- **状态管理**: Pinia
- **HTTP 客户端**: Axios
- **Web 服务器**: Nginx

### 后端
- **框架**: Django 5.0 + Django REST Framework
- **任务队列**: Celery
- **WSGI 服务器**: uWSGI
- **Python 版本**: 3.12.3

### AI 服务
- **框架**: FastAPI
- **AI 框架**: LangChain
- **大语言模型**: 阿里云通义千问
- **向量数据库**: ChromaDB
- **Python 版本**: 3.10

### 数据存储
- **关系数据库**: MySQL 8.0
- **缓存**: Redis 7
- **向量存储**: ChromaDB

### 部署
- **容器化**: Docker + Docker Compose
- **反向代理**: Nginx

## 📦 前置要求

- **Docker**: 20.10 或更高版本
- **Docker Compose**: 2.0 或更高版本
- **系统资源**:
  - 至少 4GB 可用内存
  - 至少 10GB 可用磁盘空间
- **操作系统**: Linux / macOS / Windows (with WSL2)

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone <your-repo-url>
cd oax系统(简历项目)
```

### 2. 一键启动

```bash
# 构建并启动所有服务
docker-compose up -d --build

# 查看服务状态
docker-compose ps

# 查看启动日志
docker-compose logs -f
```

### 3. 等待服务就绪

首次启动时，系统会自动执行以下初始化操作：
- ✅ 数据库迁移
- ✅ 初始化部门数据
- ✅ 创建默认用户
- ✅ 初始化请假类型

### 4. 访问系统

| 服务 | 地址 | 说明 |
|------|------|------|
| 前端页面 | http://localhost | 主应用入口 |
| 后端 API | http://localhost:8000 | Django REST API |
| AI 服务 | http://localhost:8001 | FastAPI AI 服务 |
| API 文档 | http://localhost:8001/docs | Swagger 文档 |
| 知识库管理 | http://localhost:8001/admin | 知识库后台 |

### 5. 默认登录账号

```
邮箱: xiaoming@test.com
密码: 111111
```

其他测试账号：
- dongdong@qq.com / 111111
- duoduo@qq.com / 111111
- zhangsan@qq.com / 111111
- lisi@qq.com / 111111

## 📖 部署指南

### 环境变量配置

主要配置在 `docker-compose.yml` 中，可根据需要修改：

```yaml
# MySQL 配置
MYSQL_ROOT_PASSWORD: 111111
MYSQL_DATABASE: zhiliaooa

# Django 配置
DB_HOST: mysql
DB_PORT: 3306
DB_NAME: zhiliaooa
DB_USER: root
DB_PASSWORD: 111111

# Redis 配置
REDIS_HOST: redis
REDIS_PORT: 6379

# AI 服务配置
DASHSCOPE_API_KEY: your-api-key-here
```

### 初始化 AI 知识库

```bash
# 进入 AI 服务容器
docker-compose exec ai_service bash

# 初始化知识库
python scripts/init_knowledge_base.py

# 退出容器
exit
```

### 数据持久化

以下数据会自动持久化存储：

| 数据卷 | 说明 |
|--------|------|
| `mysql_data` | MySQL 数据库数据 |
| `redis_data` | Redis 缓存数据 |
| `backend_media` | 用户上传的媒体文件 |
| `backend_static` | Django 静态文件 |
| `ai_data` | AI 向量数据库和知识库 |
| `ai_logs` | AI 服务日志 |

## 🔧 常用命令

### 服务管理

```bash
# 启动所有服务
docker-compose up -d

# 启动指定服务
docker-compose up -d backend

# 停止所有服务
docker-compose down

# 停止并删除数据卷（慎用！会清空所有数据）
docker-compose down -v

# 重启服务
docker-compose restart

# 重启指定服务
docker-compose restart backend
```

### 日志查看

```bash
# 查看所有服务日志
docker-compose logs -f

# 查看指定服务日志
docker-compose logs -f backend
docker-compose logs -f ai_service
docker-compose logs -f frontend

# 查看最近 100 行日志
docker-compose logs --tail=100 backend
```

### 进入容器

```bash
# 进入后端容器
docker-compose exec backend bash

# 进入 AI 服务容器
docker-compose exec ai_service bash

# 进入前端容器
docker-compose exec frontend sh

# 进入 MySQL 数据库
docker-compose exec mysql mysql -uroot -p111111
```

### 代码更新

```bash
# 拉取最新代码
git pull

# 重新构建并启动
docker-compose up -d --build

# 仅重建指定服务
docker-compose up -d --build backend
```

### Django 管理命令

```bash
# 进入后端容器
docker-compose exec backend bash

# 创建超级用户
python manage.py createsuperuser

# 执行数据库迁移
python manage.py migrate

# 收集静态文件
python manage.py collectstatic

# 清空数据库
python manage.py flush
```

## 🐛 故障排查

### 1. 服务无法启动

```bash
# 查看详细日志
docker-compose logs backend
docker-compose logs ai_service

# 检查端口占用（Windows）
netstat -ano | findstr "8000"
netstat -ano | findstr "8001"
netstat -ano | findstr "3306"

# 检查端口占用（Linux/Mac）
lsof -i :8000
lsof -i :8001
lsof -i :3306
```

### 2. 数据库连接失败

```bash
# 检查 MySQL 是否正常运行
docker-compose ps mysql

# 查看 MySQL 日志
docker-compose logs mysql

# 进入 MySQL 检查数据库
docker-compose exec mysql mysql -uroot -p111111 -e "SHOW DATABASES;"

# 测试数据库连接
docker-compose exec backend python manage.py dbshell
```

### 3. AI 服务无法连接

```bash
# 检查 AI 服务日志
docker-compose logs ai_service

# 测试 AI 服务健康检查
curl http://localhost:8001/health

# 检查 API Key 配置
docker-compose exec ai_service env | grep DASHSCOPE
```

### 4. 前端无法访问后端

检查以下配置：
- 前端环境变量配置（`oafront_src/.env.production`）
- Nginx 配置文件（`oafront_src/nginx_oa.conf`）
- 网络连接（确保所有服务在同一 Docker 网络）

### 5. 完全重建系统

```bash
# 停止所有容器
docker-compose down

# 删除所有容器和镜像
docker-compose down --rmi all

# 删除所有数据卷（会清空数据！）
docker-compose down -v

# 清理 Docker 缓存
docker system prune -a

# 重新构建
docker-compose up -d --build
```

## 📁 项目结构

```
oax系统(简历项目)/
├── docker-compose.yml          # Docker Compose 编排文件
├── README.md                   # 项目说明文档
│
├── oaback/                     # Django 后端
│   ├── Dockerfile             # 后端 Docker 镜像
│   ├── requirements.txt       # Python 依赖
│   ├── manage.py              # Django 管理脚本
│   ├── uwsgi.ini             # uWSGI 配置
│   └── oaback/               # Django 项目配置
│
├── RAGAgent/                   # FastAPI AI 服务
│   ├── Dockerfile             # AI 服务 Docker 镜像
│   ├── requirements.txt       # Python 依赖
│   ├── main.py               # FastAPI 入口
│   ├── data/                 # 知识库数据
│   └── logs/                 # 服务日志
│
└── oafront_src/               # Vue 前端
    ├── Dockerfile             # 前端 Docker 镜像
    ├── nginx_oa.conf         # Nginx 配置
    ├── package.json          # npm 依赖
    └── src/                  # Vue 源代码
```

## 👨‍💻 开发指南

### 本地开发环境

如需在本地开发环境运行（不使用 Docker）：

#### 后端开发

```bash
cd oaback

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 配置数据库（需要本地 MySQL）
# 修改 settings.py 中的数据库配置

# 运行迁移
python manage.py migrate

# 启动开发服务器
python manage.py runserver
```

#### AI 服务开发

```bash
cd RAGAgent

# 创建虚拟环境
python -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
export DASHSCOPE_API_KEY=your-api-key

# 启动服务
python main.py
```

#### 前端开发

```bash
cd oafront_src

# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 构建生产版本
npm run build
```

### 代码规范

- **Python**: 遵循 PEP 8 规范
- **JavaScript**: 使用 ESLint + Prettier
- **提交信息**: 遵循 Conventional Commits

## 🔒 生产环境建议

### 安全配置

- ✅ 修改所有默认密码
- ✅ 使用环境变量管理敏感信息
- ✅ 配置防火墙规则
- ✅ 启用 HTTPS（配置 SSL 证书）
- ✅ 限制数据库外部访问
- ✅ 定期更新依赖包

### 性能优化

- ✅ 增加 MySQL 内存配置
- ✅ 配置 Redis 持久化策略
- ✅ 使用 Nginx 缓存静态资源
- ✅ 配置 CDN 加速
- ✅ 启用 Gzip 压缩
- ✅ 数据库索引优化

### 监控和备份

- ✅ 配置日志收集（ELK/Loki）
- ✅ 设置监控告警（Prometheus/Grafana）
- ✅ 定期备份数据库
- ✅ 配置自动备份脚本
- ✅ 监控容器资源使用

### 扩展性

- ✅ 使用 Docker Swarm 或 Kubernetes
- ✅ 配置负载均衡（Nginx/HAProxy）
- ✅ 数据库读写分离
- ✅ 使用消息队列（RabbitMQ/Kafka）

## 📄 许可证

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📞 联系方式

如有问题或建议，请通过以下方式联系：

- 提交 [Issue](../../issues)
- 发送邮件至开发团队

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给一个 Star！**

Made with ❤️ by OA Team

</div>
