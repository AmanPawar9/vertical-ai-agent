# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-02-07

### Added
- ✨ Initial release of Vertical AI Agent
- FastAPI backend with RESTful endpoints
  - `/chat` - Main conversational endpoint
  - `/upload_pdf` - PDF ingestion for RAG
  - `/health` - Health check endpoint
- LangGraph-based agent orchestration
  - Dual-tool system (inventory lookup + specs retrieval)
  - Conditional routing with tool calling
  - Session state management
- Vector Store (FAISS) for semantic search
  - Automatic PDF chunking and embedding
  - Citation tracking for source attribution
  - Retriever with configurable similarity search (k=3)
- SQLite inventory database
  - Sample supply chain data
  - Fuzzy search support
  - Stock level tracking and location management
- Streamlit UI
  - Chat interface with message history
  - PDF upload with ingestion progress
  - Sidebar with tips and API status
  - Session state persistence
- Comprehensive error handling
  - Input validation on all endpoints
  - Graceful error messages
  - Structured logging throughout
- Environment variable configuration
  - `.env.example` template provided
  - Dynamic database and vector store paths
  - Configurable logging levels
- Documentation
  - Comprehensive README.md
  - Architecture diagrams
  - API endpoint documentation
  - Troubleshooting guide
  - CONTRIBUTING.md guidelines
- Docker support
  - Corrected Dockerfile with proper Python setup
  - Docker Compose for multi-container orchestration
  - Volume mounting for data persistence
- Startup scripts
  - Windows batch script (start.bat)
  - Unix/Linux/macOS shell script (start.sh)

### Fixed
- ✅ Dockerfile syntax and format (was Docker Compose YAML)
- ✅ LangGraph conditional edges configuration
- ✅ Missing END import in agent.py
- ✅ Error handling in vector store operations
- ✅ PDF validation on upload
- ✅ CORS configuration for frontend-backend communication

### Changed
- Enhanced main.py with CORS middleware
- Improved logging configuration
- Better error messages and user feedback
- Upgraded requirements.txt with specific versions
- Refined database initialization with more sample data

### Security
- Added .gitignore file for sensitive data protection
- Input validation on file uploads
- SQL parameterization in queries
- Environment variable protection

## [Unreleased]

### Planned Features
- [ ] Conversation history persistence (database storage)
- [ ] Advanced caching for vector store queries
- [ ] Support for multiple file formats (DOCX, TXT, etc.)
- [ ] Role-based access control (RBAC)
- [ ] Admin dashboard for inventory management
- [ ] Real-time inventory updates via API
- [ ] Multi-language query support
- [ ] Telemetry and analytics
- [ ] Mobile app support
- [ ] Export conversations to PDF
- [ ] Integration with ERP systems

### Under Investigation
- Performance optimization for large PDFs (>50MB)
- Advanced caching strategies
- Distributed deployment options

---

## Release Notes Format

### For Each Release:
```markdown
## [Version] - YYYY-MM-DD

### Added
- New features

### Fixed
- Bug fixes

### Changed
- Changes to existing functionality

### Deprecated
- Functionality to be removed

### Removed
- Removed functionality

### Security
- Security fixes and improvements
```

---

**Current Version:** v1.0.0  
**Release Date:** February 7, 2024
