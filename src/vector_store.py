from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings
import os

VECTORSTORE_PATH = "vectorstore"

def get_embeddings():
    return OllamaEmbeddings(model="nomic-embed-text")

def create_vectorstore(chunks):
    print("Création du vector store...")
    embeddings = get_embeddings()
    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local(VECTORSTORE_PATH)
    print("Vector store sauvegardé !")
    return vectorstore

def load_vectorstore():
    embeddings = get_embeddings()
    vectorstore = FAISS.load_local(
        VECTORSTORE_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )
    print("Vector store chargé !")
    return vectorstore

def vectorstore_exists():
    return os.path.exists(os.path.join(VECTORSTORE_PATH, "index.faiss"))