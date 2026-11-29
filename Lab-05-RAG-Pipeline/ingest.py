"""Read PDFs, split them into chunks, embed them with Qwen3 Embedding and store them in ChromaDB."""
from pathlib import Path

import pymupdf
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

DATA_DIR = Path("data")            # PDFs placed here are ingested by `python ingest.py`
DB_DIR = "chroma_db"               # where ChromaDB stores the vectors
COLLECTION = "university_docs"
EMBED_MODEL = "qwen3-embedding:0.6b"
CHUNK_SIZE = 800
CHUNK_OVERLAP = 150


def get_vectorstore():
    embeddings = OllamaEmbeddings(model=EMBED_MODEL)
    return Chroma(collection_name=COLLECTION, embedding_function=embeddings, persist_directory=DB_DIR)


def load_pdf(path):
    """Return one Document per page that contains text."""
    docs = []
    with pymupdf.open(path) as pdf:
        for number, page in enumerate(pdf, start=1):
            text = page.get_text().strip()
            if text:
                docs.append(Document(page_content=text, metadata={"source": Path(path).name, "page": number}))
    return docs


def split_documents(docs):
    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    return [c for c in splitter.split_documents(docs) if c.page_content.strip()]


def ingest_pdf(path, vectorstore=None):
    """Add one PDF to the database. Returns the number of chunks added (0 if it was already stored)."""
    vectorstore = vectorstore or get_vectorstore()
    name = Path(path).name
    if vectorstore.get(where={"source": name}, limit=1)["ids"]:
        return 0
    chunks = split_documents(load_pdf(path))
    ids = [f"{name}-{i}" for i in range(len(chunks))]
    for start in range(0, len(chunks), 64):
        vectorstore.add_documents(chunks[start:start + 64], ids=ids[start:start + 64])
    return len(chunks)


def list_sources(vectorstore=None):
    """Return {file name: number of chunks} for everything stored in the database."""
    vectorstore = vectorstore or get_vectorstore()
    counts = {}
    for meta in vectorstore.get(include=["metadatas"])["metadatas"]:
        counts[meta["source"]] = counts.get(meta["source"], 0) + 1
    return counts


if __name__ == "__main__":
    DATA_DIR.mkdir(exist_ok=True)
    pdfs = sorted(DATA_DIR.glob("*.pdf"))
    if not pdfs:
        print(f"No PDF files found in '{DATA_DIR}'. Add some PDFs and run this script again.")
    store = get_vectorstore()
    for pdf in pdfs:
        added = ingest_pdf(pdf, store)
        print(f"{pdf.name}: {'already stored' if added == 0 else str(added) + ' chunks added'}")
    print("Knowledge base:", list_sources(store))