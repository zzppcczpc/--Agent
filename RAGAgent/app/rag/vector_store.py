"""
向量数据库服务
"""
from pathlib import Path
from typing import List
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from app.config import settings
from app.utils.logger import logger


class VectorStoreService:
    """向量数据库服务"""
    
    def __init__(self):
        # 使用阿里云 Embedding
        from langchain_community.embeddings import DashScopeEmbeddings
        self.embeddings = DashScopeEmbeddings(
            model=settings.EMBEDDING_MODEL,
            dashscope_api_key=settings.DASHSCOPE_API_KEY
        )
        logger.info(f"初始化阿里云 Embedding 模型: {settings.EMBEDDING_MODEL}")
        
        self.persist_directory = settings.CHROMA_DB_PATH
        Path(self.persist_directory).mkdir(parents=True, exist_ok=True)
        
        self.vectorstore = None
        self._init_vectorstore()
    
    def _init_vectorstore(self):
        """初始化向量数据库"""
        try:
            self.vectorstore = Chroma(
                collection_name=settings.COLLECTION_NAME,
                embedding_function=self.embeddings,
                persist_directory=self.persist_directory
            )
            logger.info(f"向量数据库初始化成功，集合: {settings.COLLECTION_NAME}")
        except Exception as e:
            logger.error(f"向量数据库初始化失败: {e}")
            raise
    
    def load_documents(self, file_path: str) -> List[Document]:
        """加载文档"""
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        # 根据文件类型选择加载器
        if file_path.suffix == '.pdf':
            loader = PyPDFLoader(str(file_path))
        elif file_path.suffix in ['.txt', '.md']:
            loader = TextLoader(str(file_path), encoding='utf-8')
        else:
            raise ValueError(f"不支持的文件类型: {file_path.suffix}")
        
        documents = loader.load()
        logger.info(f"加载文档: {file_path.name}, 页数: {len(documents)}")
        return documents
    
    def split_documents(self, documents: List[Document]) -> List[Document]:
        """分割文档"""
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.CHUNK_SIZE,
            chunk_overlap=settings.CHUNK_OVERLAP,
            length_function=len,
        )
        
        chunks = text_splitter.split_documents(documents)
        logger.info(f"文档分割完成，块数: {len(chunks)}")
        return chunks
    
    def add_documents(self, documents: List[Document]):
        """添加文档到向量数据库"""
        if not documents:
            logger.warning("没有文档需要添加")
            return
        
        chunks = self.split_documents(documents)
        self.vectorstore.add_documents(chunks)
        logger.info(f"成功添加 {len(chunks)} 个文档块到向量数据库")
    
    def add_documents_from_directory(self, directory: str):
        """从目录批量添加文档"""
        directory = Path(directory)
        
        if not directory.exists():
            logger.error(f"目录不存在: {directory}")
            return
        
        # 支持的文件类型
        supported_extensions = ['.pdf', '.txt', '.md']
        
        for file_path in directory.rglob('*'):
            if file_path.suffix in supported_extensions:
                try:
                    documents = self.load_documents(str(file_path))
                    self.add_documents(documents)
                except Exception as e:
                    logger.error(f"处理文件失败 {file_path}: {e}")
    
    def similarity_search(self, query: str, k: int = None) -> List[Document]:
        """相似度搜索"""
        if k is None:
            k = settings.TOP_K
        
        results = self.vectorstore.similarity_search(query, k=k)
        logger.debug(f"检索到 {len(results)} 个相关文档")
        return results
    
    def get_retriever(self, k: int = None):
        """获取检索器"""
        if k is None:
            k = settings.TOP_K
        
        return self.vectorstore.as_retriever(search_kwargs={"k": k})
    
    def clear(self):
        """清空向量数据库"""
        try:
            self.vectorstore.delete_collection()
            self._init_vectorstore()
            logger.info("向量数据库已清空")
        except Exception as e:
            logger.error(f"清空向量数据库失败: {e}")


# 全局向量数据库实例
vector_store = VectorStoreService()
