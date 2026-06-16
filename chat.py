import os
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma

def run_chat(db_path):
    print("--- VAULT-TEC KNOWLEDGE RETRIEVAL TERMINAL ---")
    
    if not os.path.exists(db_path):
        print("[ERROR] Knowledge base not found. Please run ingest.py first.")
        return

    print("> Loading Vector Index...")
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    vectorstore = Chroma(
        persist_directory=db_path,
        embedding_function=embeddings,
    )
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    print("> Waking up the Brain (Llama3)...")
    llm = ChatOllama(model="llama3")
    print("> Link established. You may now query the archives.")
    print("(Type 'exit' to terminate session)")
    
    while True:
        query = input("\n[QUERY]: ")
        if query.lower() in ['exit', 'quit']:
            print("> Terminating connection. Have a S.P.E.C.I.A.L. day!")
            break
        
        if not query.strip():
            continue

        print("> Searching archives...")
        try:
            docs = retriever.invoke(query)
            context = "\n\n".join([doc.page_content for doc in docs])
            
            prompt = f"""
You are a Vault-Tec AI Assistant. Use the following pieces of retrieved context 
from the Vault's archives to answer the question. If you don't know the answer, 
just say that you don't know.

Context:
{context}

Question: {query}

Vault-Tec Recommended Answer:"""
            
            response = llm.invoke(prompt)
            print(f"\n[RESPONSE]: {response.content}")
        except Exception as e:
            print(f"[ERROR] Connection lost or data corruption: {e}")

if __name__ == "__main__":
    run_chat("chroma_db")
