"""
知识库管理 API
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
import os
from pathlib import Path
from app.config import settings
from app.utils.logger import logger
import subprocess

router = APIRouter(prefix="/api/knowledge", tags=["知识库管理"])


class DocumentInfo(BaseModel):
    """文档信息"""
    filename: str
    content: str
    size: int


class DocumentUpdate(BaseModel):
    """文档更新"""
    filename: str
    content: str


@router.get("/documents", response_model=List[DocumentInfo])
async def list_documents():
    """
    获取所有知识库文档
    """
    try:
        kb_path = Path("data/knowledge_base")
        if not kb_path.exists():
            kb_path.mkdir(parents=True, exist_ok=True)
        
        documents = []
        for file_path in kb_path.glob("*.txt"):
            try:
                content = file_path.read_text(encoding='utf-8')
                documents.append(DocumentInfo(
                    filename=file_path.name,
                    content=content,
                    size=len(content)
                ))
            except Exception as e:
                logger.error(f"读取文档失败 {file_path.name}: {e}")
        
        return documents
        
    except Exception as e:
        logger.error(f"获取文档列表失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/documents")
async def save_document(doc: DocumentUpdate):
    """
    保存文档
    """
    try:
        # 验证文件名
        if not doc.filename.endswith('.txt'):
            raise HTTPException(status_code=400, detail="只支持 .txt 文件")
        
        if '/' in doc.filename or '\\' in doc.filename:
            raise HTTPException(status_code=400, detail="文件名不能包含路径")
        
        # 保存文件
        kb_path = Path("data/knowledge_base")
        kb_path.mkdir(parents=True, exist_ok=True)
        
        file_path = kb_path / doc.filename
        file_path.write_text(doc.content, encoding='utf-8')
        
        logger.info(f"文档保存成功: {doc.filename}")
        
        return {"message": "文档保存成功", "filename": doc.filename}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"保存文档失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/rebuild")
async def rebuild_index():
    """
    重建向量数据库索引
    """
    try:
        logger.info("开始重建向量数据库索引...")
        
        # 调用初始化脚本
        script_path = Path("scripts/init_knowledge_base.py")
        if not script_path.exists():
            raise HTTPException(status_code=500, detail="初始化脚本不存在")
        
        # 执行脚本
        result = subprocess.run(
            ["python", str(script_path)],
            capture_output=True,
            text=True,
            timeout=120
        )
        
        if result.returncode != 0:
            logger.error(f"重建索引失败: {result.stderr}")
            raise HTTPException(status_code=500, detail=f"重建失败: {result.stderr}")
        
        logger.info("向量数据库索引重建成功")
        
        return {
            "message": "索引重建成功",
            "output": result.stdout
        }
        
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=500, detail="重建超时")
    except Exception as e:
        logger.error(f"重建索引失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/documents/{filename}")
async def delete_document(filename: str):
    """
    删除文档
    """
    try:
        # 验证文件名
        if '/' in filename or '\\' in filename:
            raise HTTPException(status_code=400, detail="无效的文件名")
        
        file_path = Path("data/knowledge_base") / filename
        
        if not file_path.exists():
            raise HTTPException(status_code=404, detail="文档不存在")
        
        file_path.unlink()
        
        logger.info(f"文档删除成功: {filename}")
        
        return {"message": "文档删除成功", "filename": filename}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"删除文档失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))
