from langchain_openai import OpenAIEmbeddings
from backend.core.config import settings

def get_embeddings():
    """Get embeddings model"""
    if settings.llm_provider == "openai":
        return OpenAIEmbeddings(api_key=settings.openai_api_key)
    else:
        raise ValueError(f"Unsupported embeddings provider: {settings.llm_provider}")
