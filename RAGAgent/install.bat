@echo off
REM Windows 分步安装脚本

echo 开始安装依赖...

REM 1. 安装基础依赖
echo 1. 安装基础依赖...
pip install fastapi uvicorn[standard] pydantic pydantic-settings python-dotenv

REM 2. 安装 LangChain 核心
echo 2. 安装 LangChain...
pip install langchain langchain-community langchain-openai

REM 3. 安装阿里云
echo 3. 安装阿里云 SDK...
pip install dashscope openai

REM 4. 安装向量数据库
echo 4. 安装向量数据库...
pip install chromadb langchain-chroma

REM 5. 安装其他依赖
echo 5. 安装其他依赖...
pip install httpx requests pypdf python-multipart loguru python-jose[cryptography]

echo 安装完成！
pause
