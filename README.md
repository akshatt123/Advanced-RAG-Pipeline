# Advanced RAG System

A production-ready Retrieval-Augmented Generation (RAG) system built with FastAPI, LangChain, and ChromaDB. This system can ingest documents, create vector embeddings, and answer questions using an advanced retrieval engine with re-ranking.

## 🚀 Features

- **Document Processing**: Supports PDF, TXT, MD, DOCX, DOC, RTF, ODT files
- **Advanced Retrieval**: Vector similarity search with cross-encoder re-ranking
- **REST API**: FastAPI-based web service with automatic documentation
- **ChromaDB**: Persistent vector storage
- **Google Gemini**: State-of-the-art language model integration
- **CLI Interface**: Easy-to-use command-line interface

## 📋 Prerequisites

- Python 3.11+
- Google API Key for Gemini
- UV package manager (recommended) or pip

## 🛠️ Installation

### 1. Clone the repository
```bash
git clone <repository-url>
cd Advanced_RAG_System-main
```

### 2. Create virtual environment
```bash
# Using UV (recommended)
uv venv
.venv\Scripts\activate  # Windows
# or
source .venv/bin/activate  # Linux/Mac

# Or using pip
python -m venv .venv
.venv\Scripts\activate  # Windows
# or
source .venv/bin/activate  # Linux/Mac
```

### 3. Install dependencies
```bash
# Using UV
uv sync

# Or using pip
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file in the root directory:
```bash
echo "GOOGLE_API_KEY=your_google_api_key_here" > .env
```

Replace `your_google_api_key_here` with your actual Google API key.

## 📁 Project Structure

```
Advanced_RAG_System-main/
├── app/                    # FastAPI application
│   ├── main.py            # FastAPI app definition
│   ├── api.py             # API endpoints
│   └── schemas.py         # Pydantic models
├── core/                  # Core utilities
│   ├── config.py          # Configuration management
│   ├── llm_provider.py    # LLM and embedding models
│   └── logger.py          # Logging configuration
├── ingestion/             # Document processing
│   ├── load.py            # Document loading
│   ├── chunk.py           # Text chunking
│   └── pipeline.py        # Ingestion pipeline
├── retrieval/             # Vector search
│   ├── vector_store.py    # ChromaDB interface
│   └── engine.py          # Retrieval engine with re-ranking
├── orchestrator/          # RAG orchestration
│   ├── agent.py           # QA chain
│   └── tools.py           # LangChain tools
├── data/                  # Document storage
├── main.py                # CLI entry point
└── pyproject.toml         # Project dependencies
```

## 🚀 Quick Start

### Step 1: Add Documents
Place your documents (PDF, Word, text files) in the `data/` directory.

### Step 2: Build Knowledge Base
```bash
python main.py ingest
```
This command:
- Loads all documents from the `data/` folder
- Converts them to text format
- Splits them into chunks
- Creates vector embeddings
- Stores everything in ChromaDB

### Step 3: Start the Server
```bash
python main.py serve
```
This starts the API server on `http://localhost:8000`

### Step 4: Test the API
```bash
# Option 1: Use the web interface (Recommended)
# Just open your browser and go to: http://localhost:8000

# Option 2: Use curl (Windows PowerShell)
curl -X POST "http://localhost:8000/api/ask" -H "Content-Type: application/json" -d "{\"question\": \"What is this document about?\"}"

# Option 3: Use interactive API docs
# Open your browser and go to: http://localhost:8000/docs



## 📖 Usage

### CLI Commands

| Command | Purpose | When to run |
|---------|---------|-------------|
| `python main.py ingest` | Build knowledge base | First time + when adding documents |
| `python main.py serve` | Start API server | Every time you want to use the system |
| `python main.py serve --host 0.0.0.0 --port 8000 --reload` | Start server with custom settings | For production or development |

### API Endpoints

- **GET** `/` - Health check
- **POST** `/api/ask` - Ask questions to the RAG system
  - Request body: `{"question": "Your question here"}`
  - Response: `{"answer": "Generated answer"}`

### Workflow

#### First Time Setup:
```bash
# 1. Add documents to data/ folder
# 2. Build knowledge base
python main.py ingest

# 3. Start server
python main.py serve
```

#### Daily Usage:
```bash
# Just start the server (ingestion already done)
python main.py serve
```

#### Adding New Documents:
```bash
# 1. Add new files to data/ folder
# 2. Rebuild knowledge base
python main.py ingest

# 3. Start server (or restart if already running)
python main.py serve
```

## 🧪 Testing

### Test the API

#### Option 1: Use the Web Interface (Recommended)
1. Start the server: `python main.py serve`
2. Open your browser and go to: `http://localhost:8000`
3. Use the user-friendly interface to ask questions

#### Option 2: Use curl (Command Line)
```bash
# Start server
python main.py serve

# In another terminal, test with curl (Windows PowerShell)
curl -X POST "http://localhost:8000/api/ask" -H "Content-Type: application/json" -d "{\"question\": \"What are the main topics in the documents?\"}"
```

#### Option 3: Use Interactive API Documentation
1. Start the server: `python main.py serve`
2. Open your browser and go to: `http://localhost:8000/docs`
3. Click on the `POST /api/ask` endpoint
4. Click "Try it out" button
5. Enter your question in the request body: `{"question": "Your question here"}`
6. Click "Execute" to test the API

