# Knowledge Vault -- Vault-Tec RAG System

A local Retrieval-Augmented Generation (RAG) system using Ollama + LangChain + ChromaDB. Ingest PDF documents and query them via a terminal chat interface.

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com) installed and running

## Setup

```bash
chmod +x setup.sh && ./setup.sh
```

This will:
1. Create a Python virtual environment (`venv/`)
2. Install Python dependencies (`requirements.txt`)
3. Pull the `llama3` and `nomic-embed-text` models via Ollama

## Usage

### 1. Ingest Documents

Place `.pdf` files in the `docs/` directory, then run:

```bash
source venv/bin/activate
python ingest.py
```

Documents are split into chunks, embedded, and stored in a local Chroma vector database (`chroma_db/`).

### 2. Chat

```bash
source venv/bin/activate
python chat.py
```

Enter queries at the `[QUERY]:` prompt. Type `exit` or `quit` to end the session.

## Project Structure

```
.
+-- chat.py           # Query terminal (retriever + LLM)
+-- ingest.py         # PDF ingestion pipeline
+-- requirements.txt  # Python dependencies
+-- setup.sh          # One-shot environment setup
+-- docs/             # Place PDF files here
+-- chroma_db/        # Vector store (auto-generated)
+-- venv/             # Python virtual environment
```

## Notes

- Requires Ollama to be running locally on the default port.
- Uses `llama3` for generation and `nomic-embed-text` for embeddings.
- Retriever returns top-3 relevant chunks per query.
