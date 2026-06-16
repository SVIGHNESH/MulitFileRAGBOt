#!/bin/bash
echo "--- VAULT-TEC RAG SETUP ---"
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

echo "> Pulling required local models..."
ollama pull llama3
ollama pull nomic-embed-text

echo "> Setup complete."
