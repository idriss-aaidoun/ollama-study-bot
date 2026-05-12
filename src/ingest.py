from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_documents(file_path: str):
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    return documents

def split_documents(documents, chunk_size=500, chunk_overlap=50):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    chunks = splitter.split_documents(documents)
    return chunks

def ingest(file_path: str):
    print(f"Chargement de : {file_path}")
    docs = load_documents(file_path)
    print(f"{len(docs)} page(s) chargée(s)")
    chunks = split_documents(docs)
    print(f"{len(chunks)} chunks créés")
    return chunks