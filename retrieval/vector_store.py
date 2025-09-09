from langchain_community.vectorstores import Chroma
from core.llm_provider import embedding_model
from core.config import settings
from core.logger import get_logger

logger = get_logger(__name__)

def get_vector_store():
    """Initializes and returns the local Chroma vector store."""
    logger.info("Loading local ChromaDB vector store.")
    vector_store = Chroma(
        persist_directory=settings.VECTOR_STORE_PATH, 
        embedding_function=embedding_model
    )
    return vector_store