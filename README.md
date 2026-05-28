# 🚀 Real-Time RAG System

A production-style **Real-Time Retrieval-Augmented Generation (RAG) System** built using **FastAPI, ChromaDB, Sentence Transformers, OpenAI, and Streaming Responses**.

This project enables users to upload PDF documents, generate embeddings, store vectorized chunks in ChromaDB, and query documents intelligently using semantic search and LLM-powered responses.

---

# ✨ Features

* 📄 PDF Upload & Processing
* ✂️ Intelligent Text Chunking
* 🧠 Embedding Generation using Sentence Transformers
* 🗂️ Vector Storage with ChromaDB
* 🔍 Semantic Search & Retrieval
* 🤖 LLM-Powered Question Answering
* ⚡ Streaming AI Responses
* 🧵 Conversational Chat History
* 🧱 Modular Backend Architecture
* 🐳 Docker & Docker Compose Support
* 🛠️ Custom Exception Handling
* 📜 Logging Support

---

# 🏗️ Tech Stack

## Backend

* FastAPI
* Python

## AI & NLP

* Sentence Transformers
* OpenAI API
* LangChain Text Splitters

## Vector Database

* ChromaDB

## Deployment & DevOps

* Docker
* Docker Compose

---

# 📂 Project Structure

```bash
RAG_based_System/
│
├── api/
│   ├── document_api.py
│   ├── query_api.py
│   └── upload_api.py
│
├── config/
│   └── settings.py
│
├── schemas/
│   └── query_schema.py
│
├── services/
│   ├── chromadb/
│   │   └── client.py
│   ├── connection_manager.py
│   ├── openai_client.py
│   └── redis.py
│
├── src/
│   ├── nodes/
│   │   ├── query_node.py
│   │   └── upload_node.py
│   │
│   └── tools/
│       ├── document_loader.py
│       ├── embedder.py
│       ├── streaming.py
│       └── text_chunker.py
│
├── utils/
│   ├── custom_exception.py
│   └── logger.py
│
├── uploads/
├── chroma_db/
├── Dockerfile
├── docker-compose.yml
├── main.py
├── pyproject.toml
└── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/wajeehaghazi/real-time-rag-system.git

cd real-time-rag-system
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

Activate environment:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

---

## 3️⃣ Install Dependencies

Using uv:

```bash
uv sync
```

or

```bash
uv pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
```

---

# ▶️ Run the Project

```bash
uvicorn main:app --reload
```

Server runs at:

```bash
http://127.0.0.1:8000
```

---

# 📘 API Documentation

FastAPI Swagger Docs:

```bash
http://127.0.0.1:8000/docs
```

---

# 📤 Upload Document API

## Endpoint

```http
POST /upload
```

## Supported Files

* PDF

---

# ❓ Query RAG API

## Endpoint

```http
POST /query
```

## Request Body

```json
{
  "question": "Tell me about the AI projects."
}
```

---

# ⚡ Streaming Query API

## Endpoint

```http
POST /stream-query
```

Streams token-by-token responses similar to ChatGPT.

---

# 🧠 How the RAG Pipeline Works

```text
PDF Upload
    ↓
Text Extraction
    ↓
Chunking
    ↓
Embedding Generation
    ↓
ChromaDB Vector Storage
    ↓
Semantic Retrieval
    ↓
Context Injection
    ↓
LLM Response Generation
    ↓
Streaming Response
```

---

# 🐳 Docker Support

## Build Container

```bash
docker build -t rag-system .
```

## Run Container

```bash
docker run -p 8000:8000 rag-system
```

---

# 🐳 Docker Compose

```bash
docker-compose up --build
```

---

# 📌 Future Improvements

* Multi-file querying
* Redis caching
* Authentication & Authorization
* Persistent conversational memory
* Hybrid search
* WebSocket streaming
* Frontend integration
* Multi-modal RAG
* LangGraph integration

is project helpful, consider giving it a ⭐ on GitHub.
