from langchain_community.vectorstores import FAISS
from .embedding import get_embedding

def build_vector_store(chunks,embedding):
    
    """构建向量存储，用于 RAG 检索。"""
    db = FAISS.from_documents(
        chunks,
        embedding
    )

    db.save_local(
        "data/faiss_index"
    )

    return db
def load_vector_store():
    # 加载已经建立好的知识库
    embedding = get_embedding()

    db = FAISS.load_local(
        "data/faiss_index",
        embedding,
        allow_dangerous_deserialization=True
    )
    return db