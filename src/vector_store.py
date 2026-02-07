import os
import logging
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logger = logging.getLogger(__name__)

VECTOR_DB_PATH = os.getenv("VECTOR_DB_PATH", "faiss_index")

def ingest_documents(pdf_directory: str):
    """
    Reads PDFs, chunks them, and creates a Vector Store.
    
    Args:
        pdf_directory: Path to directory containing PDF files
        
    Returns:
        vectorstore: FAISS vectorstore object or None if no PDFs found
    """
    try:
        if not os.path.exists(pdf_directory):
            logger.warning(f"PDF directory not found: {pdf_directory}")
            return None
        
        docs = []
        pdf_files = [f for f in os.listdir(pdf_directory) if f.lower().endswith(".pdf")]
        
        if not pdf_files:
            logger.info("No PDFs found to ingest.")
            return None
        
        for file in pdf_files:
            try:
                loader = PyPDFLoader(os.path.join(pdf_directory, file))
                docs.extend(loader.load())
                logger.info(f"Loaded PDF: {file}")
            except Exception as e:
                logger.error(f"Error loading PDF {file}: {e}")
                continue

        if not docs:
            logger.warning("No documents loaded from PDFs.")
            return None

        # Chunking strategy optimized for technical tables/specs
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000, 
            chunk_overlap=200
        )
        splits = text_splitter.split_documents(docs)

        # Create Vector Store
        vectorstore = FAISS.from_documents(
            documents=splits, 
            embedding=OpenAIEmbeddings()
        )
        vectorstore.save_local(VECTOR_DB_PATH)
        logger.info(f"✅ Ingested {len(splits)} chunks from {len(docs)} pages.")
        return vectorstore
    
    except Exception as e:
        logger.error(f"Error during document ingestion: {e}")
        raise

def get_retriever():
    """
    Loads the vector store and returns a retriever.
    
    Returns:
        retriever: FAISS retriever configured for similarity search
        
    Raises:
        ValueError: If vector store not found
    """
    try:
        if not os.path.exists(VECTOR_DB_PATH):
            raise ValueError(
                f"Vector store not found at {VECTOR_DB_PATH}. "
                "Please upload and ingest PDF documents first."
            )
        
        vectorstore = FAISS.load_local(
            VECTOR_DB_PATH, 
            OpenAIEmbeddings(), 
            allow_dangerous_deserialization=True
        )
        logger.info("Vector store loaded successfully")
        return vectorstore.as_retriever(search_kwargs={"k": 3})
    
    except Exception as e:
        logger.error(f"Error loading vector store: {e}")
        raise