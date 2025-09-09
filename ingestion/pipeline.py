from langchain_community.vectorstores import Chroma
from langchain.schema import Document as LangChainDocument # Import with an alias for clarity
from .load import load_documents
from .chunk import chunk_documents
from core.llm_provider import embedding_model
from core.config import settings
from core.logger import get_logger

logger = get_logger(__name__)

def run_ingestion_pipeline():
    """
    Runs the full ingestion pipeline:
    1. Loads documents using LangChain Document Loaders.
    2. Chunks the documents.
    3. Creates embeddings and stores them in ChromaDB.
    """
    # 1. Load documents using LangChain Document Loaders (returns LangChain Documents)
    loaded_docs = load_documents()
    if not loaded_docs:
        logger.warning("No documents were loaded. Exiting.")
        return
        
    # 2. Documents are already in LangChain format, no conversion needed
    docs_to_chunk = loaded_docs

    # 3. Chunk the converted documents
    chunked_docs = chunk_documents(docs_to_chunk)
    
    # 4. Create or update the vector store
    logger.info("Creating/updating vector store...")
    vector_store = Chroma.from_documents(
        documents=chunked_docs,
        embedding=embedding_model,
        persist_directory=settings.VECTOR_STORE_PATH
    )
    
    # Ensure data is saved to disk
    vector_store.persist()
    
    logger.info("Ingestion complete!")
    logger.info(f"Vector store created at: {settings.VECTOR_STORE_PATH}")