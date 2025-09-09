import os
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader, UnstructuredFileLoader
from langchain.schema import Document as LangChainDocument
from core.logger import get_logger

# Get a logger for this module
logger = get_logger(__name__)

def load_documents(data_dir: str = "data"):
    """
    Loads and parses all documents from the specified directory using LangChain Document Loaders.
    Supports multiple file formats including PDF, TXT, DOCX, and more.
    """
    logger.info(f"Starting document loading from directory: {data_dir}")
    
    if not os.path.isdir(data_dir):
        logger.error(f"The path '{data_dir}' is not a valid directory. Please check the path.")
        return []

    # Find all files in the directory
    file_paths = []
    supported_extensions = ['.pdf', '.txt', '.md', '.docx', '.doc', '.rtf', '.odt']
    
    for root, dirs, files in os.walk(data_dir):
        for file in files:
            if any(file.lower().endswith(ext) for ext in supported_extensions):
                file_paths.append(os.path.join(root, file))
    
    if not file_paths:
        logger.warning(f"No supported files found in the directory: {data_dir}. Supported formats: {supported_extensions}")
        return []

    logger.info(f"Found {len(file_paths)} supported file(s) to parse: {file_paths}")

    # Process each file with appropriate loader
    all_docs = []
    for file_path in file_paths:
        try:
            logger.info(f"--> Parsing file: {file_path}...")
            
            # Choose appropriate loader based on file extension
            if file_path.lower().endswith('.pdf'):
                loader = PyPDFLoader(file_path)
            else:
                # Use UnstructuredFileLoader for other formats
                loader = UnstructuredFileLoader(file_path)
            
            # Load the document
            parsed_file_docs = loader.load()
            
            if parsed_file_docs:
                logger.info(f"--> Successfully parsed {file_path}, found {len(parsed_file_docs)} document sections.")
                all_docs.extend(parsed_file_docs)
            else:
                logger.warning(f"--> Parsing {file_path} resulted in no documents.")

        except Exception as e:
            logger.error(f"--> Failed to parse file {file_path}. Error: {e}", exc_info=True)
    
    logger.info(f"\n Total document sections parsed from all files: {len(all_docs)}")
    return all_docs