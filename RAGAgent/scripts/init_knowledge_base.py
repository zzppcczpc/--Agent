"""
初始化知识库脚本
"""
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from app.rag.vector_store import vector_store
from app.utils.logger import logger


def main():
    """初始化知识库"""
    logger.info("开始初始化知识库...")
    
    # 知识库文档目录
    knowledge_base_dir = project_root / "data" / "knowledge_base"
    
    if not knowledge_base_dir.exists():
        logger.warning(f"知识库目录不存在: {knowledge_base_dir}")
        knowledge_base_dir.mkdir(parents=True, exist_ok=True)
        logger.info(f"已创建知识库目录: {knowledge_base_dir}")
        logger.info("请将文档放入该目录后重新运行此脚本")
        return
    
    # 清空现有数据
    logger.info("清空现有向量数据库...")
    vector_store.clear()
    
    # 批量添加文档
    logger.info(f"从目录加载文档: {knowledge_base_dir}")
    vector_store.add_documents_from_directory(str(knowledge_base_dir))
    
    logger.info("知识库初始化完成！")


if __name__ == "__main__":
    main()
