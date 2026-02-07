# 🛡️ Vertical AI: Supply Chain QA Agent

A sophisticated AI-powered supply chain management system that integrates inventory database lookups with technical specification document retrieval using LangGraph and RAG (Retrieval-Augmented Generation).

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## 🎯 Overview

**Vertical AI** is an intelligent agent designed for QA Engineers (persona: "Alex") to seamlessly query both inventory databases and technical specification documents in a single conversation. It leverages:

- **LangGraph**: For orchestrating complex agent workflows
- **FAISS**: Vector database for semantic search over technical documents
- **OpenAI GPT-4**: For intelligent query understanding and response generation
- **FastAPI**: RESTful backend API
- **Streamlit**: User-friendly web interface

The system enables engineers to ask questions like:
> "Do we have enough ISO-compliant capacitors in Warehouse A and what are their voltage specifications?"

And receive comprehensive answers combining inventory data and technical specifications.

## ✨ Features

### Core Capabilities
- ✅ **Dual-tool Agent System**: Access inventory and specs simultaneously
- ✅ **PDF Ingestion**: Upload and index technical datasheets automatically
- ✅ **Semantic Search**: Find specifications using natural language queries
- ✅ **Inventory Lookup**: Fuzzy search inventory database by SKU or part name
- ✅ **Citation Enforcement**: All spec data sources are tracked and cited
- ✅ **Chat History**: Persistent conversation context within sessions
- ✅ **Error Handling**: Comprehensive error management and logging

### User Interface
- 📱 Modern Streamlit web interface
- 🎨 Responsive design with custom CSS
- 📂 Built-in PDF upload and ingestion
- 💬 Real-time chat with streaming support
- 📊 Session state management

### Backend Infrastructure
- 🔌 RESTful API with health checks
- 🗄️ SQLite database for inventory management
- 🔐 CORS-enabled for frontend communication
- 📝 Comprehensive logging throughout
- ⚙️ Environment variable configuration

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Streamlit UI (Port 8501)                 │
│                   (Chat Interface + Upload)                 │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP Requests
                         ▼
┌─────────────────────────────────────────────────────────────┐
│             FastAPI Backend (Port 8000)                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   /chat      │  │ /upload_pdf  │  │  /health     │      │
│  └──────┬───────┘  └──────┬───────┘  └──────────────┘      │
└─────────┼────────────────┼──────────────────────────────────┘
          │                │
          ▼                ▼
    ┌──────────────┐  ┌──────────────┐
    │  LangGraph   │  │ PDF Ingestion│
    │   Agent      │  │ & Vectorize  │
    └──────┬───────┘  └──────┬───────┘
           │                 │
    ┌──────┴──────────────────┴───────┐
    │                                  │
    ▼                                  ▼
┌──────────────────────┐    ┌──────────────────┐
│  Inventory DB        │    │ FAISS Vector DB  │
│  (SQLite)            │    │ (Technical Specs)│
└──────────────────────┘    └──────────────────┘
```

## 📋 Prerequisites

Before you begin, ensure you have:

- **Python 3.11+** installed
- **OpenAI API Key** (for GPT-4 and embeddings)
- **Docker & Docker Compose** (optional, for containerized deployment)
- **pip** or **conda** for package management

## 🚀 Installation

### Option 1: Local Installation

1. **Clone the repository:**
   ```bash
   cd vertical-ai-agent
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

### Option 2: Docker Installation

1. **Build and run with Docker Compose:**
   ```bash
   docker-compose up --build
   ```
   This will start both FastAPI (port 8000) and Streamlit (port 8501).

2. **Or use Docker directly:**
   ```bash
   docker build -t vertical-ai-agent .
   docker run -p 8000:8000 -p 8501:8501 --env-file .env -v $(pwd)/data:/app/data vertical-ai-agent
   ```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
# OpenAI Configuration (Required)
OPENAI_API_KEY=sk-your-api-key-here

# Application Configuration (Optional)
DATABASE_URL=sqlite:///inventory.db
VECTOR_DB_PATH=faiss_index
PDF_UPLOAD_DIR=data/specs
LOG_LEVEL=INFO
API_URL=http://localhost:8000
```

### Database Initialization

The SQLite database is automatically initialized on first run with sample data:

| SKU | Name | Stock | Location | Specs |
|-----|------|-------|----------|-------|
| CAP-HV-500 | High-Voltage Capacitor Type A | 150 | Warehouse A, Row 3 | 500V, 10uF, ISO 2024 |
| RES-10K-001 | Resistor 10k Ohm | 5000 | Warehouse B, Bin 12 | 10k Ohm, 5% |
| CAP-LV-200 | Low-Voltage Capacitor | 0 | - | 200V, 47uF |

## 💡 Usage

### Starting the Application

1. **Start the FastAPI backend:**
   ```bash
   python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **In a new terminal, start the Streamlit frontend:**
   ```bash
   streamlit run ui/app.py --server.port=8501
   ```

3. **Open your browser:**
   - Frontend: http://localhost:8501
   - API Docs: http://localhost:8000/docs
   - OpenAPI Schema: http://localhost:8000/openapi.json

### Example Queries

- **"Do we have capacitors in stock?"** → Returns inventory matches
- **"What's the voltage specification for CAP-HV-500?"** → Returns specs from datasheets
- **"Check availability and compliance requirements for high voltage capacitors"** → Combines inventory + specs
- **"List all resistors and their tolerance ratings"** → Fuzzy search with specs

### PDF Upload

1. Go to the sidebar in the Streamlit app
2. Click "Choose a PDF file" and select a technical datasheet
3. Click "📤 Ingest PDF"
4. Once successful, you can query specifications from the uploaded document

## 🔌 API Endpoints

### POST `/chat`
Main conversational endpoint.

**Request:**
```json
{
  "query": "Do we have ISO-compliant capacitors?",
  "thread_id": "default_thread"
}
```

**Response:**
```json
{
  "response": "Yes, we have CAP-HV-500 in stock at Warehouse A, Row 3. It is ISO 2024 compliant..."
}
```

### POST `/upload_pdf`
Ingest PDF documents into the vector store.

**Request:** Multipart form with PDF file

**Response:**
```json
{
  "status": "success",
  "filename": "datasheet.pdf",
  "message": "PDF ingested and indexed successfully."
}
```

### GET `/health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "service": "Vertical AI Agent API"
}
```

## 📁 Project Structure

```
vertical-ai-agent/
├── src/
│   ├── __init__.py
│   ├── main.py              # FastAPI application & endpoints
│   ├── agent.py             # LangGraph agent orchestration
│   ├── tools.py             # Tool definitions (reserved)
│   ├── database.py          # SQLite inventory DB management
│   └── vector_store.py      # FAISS vector store & PDF ingestion
├── ui/
│   └── app.py               # Streamlit web interface
├── data/
│   └── specs/               # Uploaded PDF storage
├── Dockerfile               # Container image definition
├── docker-compose.yml       # Multi-container orchestration
├── requirements.txt         # Python dependencies
├── .env.example             # Environment variable template
└── README.md                # This file
```

### Key Files Explained

**src/main.py**
- FastAPI application setup
- Chat endpoint for agent queries
- PDF upload handling
- Health check endpoint
- CORS configuration

**src/agent.py**
- LangGraph workflow definition
- Tool definitions: `check_inventory_tool`, `lookup_specs_tool`
- Agent state management
- Conditional routing logic

**src/database.py**
- SQLite database initialization
- Inventory query functionality
- Fuzzy search implementation
- Error handling and logging

**src/vector_store.py**
- PDF document loading and chunking
- FAISS vector store creation
- Retriever initialization
- Source citation tracking

**ui/app.py**
- Streamlit UI components
- Chat interface
- File upload handler
- Session state management

## 🐛 Troubleshooting

### Issue: "Vector store not found"
**Solution:** Upload a PDF first via the Streamlit interface before querying specifications.

### Issue: "API Connection Error"
**Solution:** Ensure FastAPI backend is running on http://localhost:8000
```bash
python -m uvicorn src.main:app --host 0.0.0.0 --port 8000
```

### Issue: "OPENAI_API_KEY not found"
**Solution:** Create a `.env` file with your OpenAI API key:
```bash
cp .env.example .env
# Edit .env with your key
```

### Issue: "No PDFs found to ingest"
**Solution:** Verify the PDF upload directory exists and contains PDF files:
```bash
ls data/specs/
```

### Issue: Port 8000 or 8501 already in use
**Solution:** Use different ports:
```bash
# Backend on 8001
python -m uvicorn src.main:app --port 8001

# Frontend on 8502
streamlit run ui/app.py --server.port=8502
```

### Issue: Memory error with large PDFs
**Solution:** Reduce chunk size in `src/vector_store.py`:
```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,  # Reduced from 1000
    chunk_overlap=100  # Reduced from 200
)
```

## 📊 Monitoring & Logs

The application uses Python's standard logging module. Check logs:

```bash
# View logs during execution (set LOG_LEVEL in .env)
# INFO, DEBUG, WARNING, ERROR are supported
```

Logs include:
- API request/response tracking
- Database operations
- Vector store ingestion
- Agent decisions and tool calls

## 🔒 Security Considerations

1. **API Keys**: Never commit `.env` files with API keys
2. **CORS**: Configure properly for production use
3. **Input Validation**: All user inputs are validated
4. **Database**: Use proper SQL parameterization (already implemented)
5. **File Uploads**: Only PDF files are accepted

## 🤝 Contributing

To contribute to this project:

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Make your changes
3. Test thoroughly
4. Commit with clear messages: `git commit -m "Add feature: ..."`
5. Push to the branch: `git push origin feature/your-feature`
6. Create a Pull Request


## 🆘 Support

For issues, questions, or improvements:
- Check the [Troubleshooting](#troubleshooting) section
- Review the [API Endpoints](#api-endpoints) documentation
- Check application logs for detailed error messages

## 🎓 Technology Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| Backend Framework | FastAPI | 0.104.1 |
| Agent Orchestration | LangGraph | 0.0.22 |
| LLM | OpenAI GPT-4o | Latest |
| Vector Database | FAISS | 1.7.4 |
| Web Frontend | Streamlit | 1.29.0 |
| Database | SQLite | Built-in |
| Language | Python | 3.11+ |

---

**Built with ❤️ for supply chain engineers | Vertical AI Agent v1.0.0**
