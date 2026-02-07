from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from src.agent import app as agent_app
from src.vector_store import ingest_documents
from src.database import init_db
import shutil
import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
logger = logging.getLogger(__name__)

app = FastAPI(title="Vertical AI Agent API", version="1.0.0")

# Add CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize DB on startup
@app.on_event("startup")
async def startup_event():
    try:
        init_db()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")

class ChatRequest(BaseModel):
    query: str
    thread_id: str = "default_thread"

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    """
    Main endpoint for asking questions about inventory and technical specs.
    """
    try:
        if not request.query or not request.query.strip():
            raise HTTPException(status_code=400, detail="Query cannot be empty")
        
        inputs = {"messages": [("user", request.query)]}
        config = {"configurable": {"thread_id": request.thread_id}}
        
        # Run the LangGraph agent
        final_state = agent_app.invoke(inputs, config=config)
        
        # Extract final response
        if not final_state.get("messages"):
            raise HTTPException(status_code=500, detail="Agent failed to generate response")
        
        last_msg = final_state["messages"][-1]
        return {"response": last_msg.content}
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Chat endpoint error: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):
    """
    Ingest PDFs into the RAG system.
    """
    try:
        if not file.filename.lower().endswith(".pdf"):
            raise HTTPException(status_code=400, detail="Only PDF files are supported")
        
        upload_dir = os.getenv("PDF_UPLOAD_DIR", "data/specs")
        os.makedirs(upload_dir, exist_ok=True)
        file_path = os.path.join(upload_dir, file.filename)
        
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        logger.info(f"PDF uploaded: {file.filename}")
        
        # Trigger ingestion
        ingest_documents(upload_dir)
        
        return {
            "status": "success",
            "filename": file.filename,
            "message": "PDF ingested and indexed successfully."
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"PDF upload error: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to upload PDF: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "Vertical AI Agent API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)