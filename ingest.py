import os
import pymupdf
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

def extract_text_from_pdf(filepath):
    doc = pymupdf.open(filepath)
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    return text

def ingest_pdfs(pdf_folder, db_path):
    print(f"--- VAULT-TEC INGESTION PROTOCOL ---")
    print(f"> Scanning Vault archives in: {pdf_folder}")
    
    documents = []
    if not os.path.exists(pdf_folder):
        os.makedirs(pdf_folder)
        
    for file in os.listdir(pdf_folder):
        if file.endswith(".pdf"):
            print(f"> Ingesting: {file}")
            text = extract_text_from_pdf(os.path.join(pdf_folder, file))
            doc = Document(page_content=text, metadata={"source": file})
            documents.append(doc)
    
    if not documents:
        print("[WARNING] No PDF documents found. The Vault remains empty.")
        return None

    print("> Fragmenting documents for optimal retrieval...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, 
        chunk_overlap=200,
        add_start_index=True
    )
    chunks = text_splitter.split_documents(documents)
    print(f"> Generated {len(chunks)} data fragments.")

    print("> Initializing Vector Index (ChromaDB)...")
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=db_path,

    )
    
    print("> Indexing complete. Knowledge successfully stored.")
    return vectorstore

if __name__ == "__main__":
    os.makedirs("docs", exist_ok=True)
    ingest_pdfs("docs", "chroma_db")
