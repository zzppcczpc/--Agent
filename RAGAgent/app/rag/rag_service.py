"""
RAG 问答服务
"""
from typing import List, Tuple
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.documents import Document

from app.config import settings
from app.rag.vector_store import vector_store
from app.utils.logger import logger


class RAGService:
    """RAG 问答服务"""
    
    def __init__(self):
        # 直接硬编码 API Key（临时测试用）
        self.llm = ChatOpenAI(
            model="qwen-plus",
            openai_api_key="sk-bfd8676bba9e49ca9545c6d4b4305710",
            openai_api_base="https://dashscope.aliyuncs.com/compatible-mode/v1",
            temperature=0.7
        )
        
        self.prompt_template = self._create_prompt_template()
        self.chain = self.prompt_template | self.llm | StrOutputParser()
    
    def _create_prompt_template(self) -> ChatPromptTemplate:
        """创建提示词模板"""
        template = """你是一个专业的 HR 助手，负责回答员工关于公司政策、考勤制度、请假规定等问题。

请根据以下参考资料回答用户的问题。如果参考资料中没有相关信息，请诚实地告诉用户你不知道，不要编造答案。

参考资料：
{context}

用户问题：{question}

请用专业、友好的语气回答，并在回答中引用参考资料的来源。
"""
        
        return ChatPromptTemplate.from_template(template)
    
    def retrieve_documents(self, query: str, k: int = None) -> List[Document]:
        """检索相关文档"""
        if k is None:
            k = settings.TOP_K
        
        documents = vector_store.similarity_search(query, k=k)
        logger.info(f"检索到 {len(documents)} 个相关文档")
        return documents
    
    def format_context(self, documents: List[Document]) -> str:
        """格式化上下文"""
        context_parts = []
        
        for i, doc in enumerate(documents, 1):
            source = doc.metadata.get('source', '未知来源')
            content = doc.page_content.strip()
            context_parts.append(f"【参考资料 {i}】\n来源: {source}\n内容: {content}\n")
        
        return "\n".join(context_parts)
    
    async def answer_question(
        self,
        question: str,
        k: int = None
    ) -> Tuple[str, List[str]]:
        """
        回答问题
        
        Args:
            question: 用户问题
            k: 检索文档数量
        
        Returns:
            (答案, 参考来源列表)
        """
        try:
            # 1. 检索相关文档
            documents = self.retrieve_documents(question, k)
            
            if not documents:
                return "抱歉，我在知识库中没有找到相关信息。", []
            
            # 2. 格式化上下文
            context = self.format_context(documents)
            
            # 3. 生成答案
            answer = await self.chain.ainvoke({
                "context": context,
                "question": question
            })
            
            # 4. 提取来源
            sources = list(set([
                doc.metadata.get('source', '未知来源')
                for doc in documents
            ]))
            
            logger.info(f"成功回答问题: {question[:50]}...")
            return answer, sources
            
        except Exception as e:
            logger.error(f"回答问题失败: {e}")
            return f"抱歉，处理您的问题时出现错误: {str(e)}", []
    
    async def summarize_policy(self, policy_name: str) -> str:
        """总结特定政策"""
        question = f"请详细介绍{policy_name}的相关规定"
        answer, _ = await self.answer_question(question, k=5)
        return answer


# 全局 RAG 服务实例
rag_service = RAGService()
