"""Retrieve the most relevant chunks from ChromaDB and answer the question with Llama 3.2 3B."""
from langchain_ollama import ChatOllama

from ingest import get_vectorstore

LLM_MODEL = "llama3.2:3b"
TOP_K = 4

SYSTEM_PROMPT = (
    "You are a university knowledge assistant. Answer the question using ONLY the context below. "
    "If the answer is not in the context, say that you could not find it in the documents. "
    "Keep the answer clear and concise."
)


def retrieve(question, k=TOP_K, vectorstore=None):
    """Return a list of (Document, distance) pairs. A smaller distance means a closer match."""
    vectorstore = vectorstore or get_vectorstore()
    return vectorstore.similarity_search_with_score(question, k=k)


def build_messages(question, results):
    context = "\n\n".join(
        f"[{i}] (source: {doc.metadata.get('source')}, page {doc.metadata.get('page')})\n{doc.page_content}"
        for i, (doc, _) in enumerate(results, start=1)
    )
    return [("system", f"{SYSTEM_PROMPT}\n\nContext:\n{context}"), ("human", question)]


def get_llm():
    return ChatOllama(model=LLM_MODEL, temperature=0.1, num_ctx=4096)


def answer(question, k=TOP_K):
    """Return (answer text, retrieved chunks)."""
    results = retrieve(question, k)
    if not results:
        return "The knowledge base is empty. Run ingest.py or upload a PDF first.", []
    response = get_llm().invoke(build_messages(question, results))
    return response.content, results


if __name__ == "__main__":
    print("University knowledge assistant. Type a question, or 'quit' to stop.")
    while True:
        question = input("\nQuestion: ").strip()
        if question.lower() in {"quit", "exit", ""}:
            break
        text, sources = answer(question)
        print("\nAnswer:", text)
        print("\nSources:")
        for doc, score in sources:
            print(f"  - {doc.metadata['source']}, page {doc.metadata['page']} (distance {score:.3f})")