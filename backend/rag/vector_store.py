from langchain_community.vectorstores import Chroma
from backend.rag.embeddings import get_embeddings
from backend.core.config import settings

def get_vector_store():
    """Get or create vector store"""
    embeddings = get_embeddings()
    
    vector_store = Chroma(
        persist_directory=settings.vector_db_path,
        embedding_function=embeddings
    )
    
    return vector_store
