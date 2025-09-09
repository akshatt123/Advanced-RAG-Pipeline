from langchain.text_splitter import RecursiveCharacterTextSplitter
from core.logger import get_logger

logger = get_logger(__name__)

def chunk_documents(docs: list):
    """Chunks documents using a recursive character text splitter."""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
        add_start_index=True, # Helps with source tracking
    )
    
    logger.info("Chunking documents...")
    chunked_documents = text_splitter.split_documents(docs)
    logger.info(f"Created {len(chunked_documents)} chunks.")
    return chunked_documents