"""Streamlit chat window for the university knowledge assistant."""
from pathlib import Path

import streamlit as st

from ingest import DATA_DIR, get_vectorstore, ingest_pdf, list_sources
from rag_pipeline import TOP_K, build_messages, get_llm, retrieve

UPLOAD_DIR = Path("uploaded_pdfs")
UPLOAD_DIR.mkdir(exist_ok=True)

st.set_page_config(page_title="University Knowledge Assistant", page_icon="🎓")
st.title("🎓 University Knowledge Assistant")
st.caption("Answers come only from the PDFs in the knowledge base (Llama 3.2 3B + Qwen3 Embedding + ChromaDB).")


@st.cache_resource
def load_store():
    return get_vectorstore()


store = load_store()

# ---------- Sidebar: knowledge base ----------
with st.sidebar:
    st.header("Knowledge base")

    uploads = st.file_uploader("Upload your own PDFs", type="pdf", accept_multiple_files=True)
    if st.button("Add uploaded PDFs", disabled=not uploads):
        for file in uploads:
            path = UPLOAD_DIR / file.name
            path.write_bytes(file.getbuffer())
            with st.spinner(f"Reading and indexing {file.name}..."):
                added = ingest_pdf(path, store)
            if added:
                st.success(f"{file.name}: {added} chunks added")
            else:
                st.info(f"{file.name} is already in the knowledge base")

    pdfs_in_folder = sorted(Path(DATA_DIR).glob("*.pdf"))
    if st.button("Add all PDFs from the data folder", disabled=not pdfs_in_folder):
        for pdf in pdfs_in_folder:
            with st.spinner(f"Reading and indexing {pdf.name}..."):
                added = ingest_pdf(pdf, store)
            st.write(f"{pdf.name}: {'already stored' if added == 0 else str(added) + ' chunks added'}")

    st.subheader("Documents available")
    sources = list_sources(store)
    if sources:
        for name, count in sorted(sources.items()):
            st.write(f"📄 {name} ({count} chunks)")
    else:
        st.write("No documents yet. Upload a PDF to start.")

    top_k = st.slider("Chunks retrieved per question", 1, 8, TOP_K)

# ---------- Chat ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            with st.expander("Sources"):
                for line in message["sources"]:
                    st.write(line)

question = st.chat_input("Ask a question about your documents")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        if not sources:
            reply, source_lines = "The knowledge base is empty. Please upload a PDF first.", []
            st.markdown(reply)
        else:
            results = retrieve(question, top_k, store)
            llm = get_llm()
            reply = st.write_stream(chunk.content for chunk in llm.stream(build_messages(question, results)))
            source_lines = [
                f"**{doc.metadata['source']}**, page {doc.metadata['page']} (distance {score:.3f}): {doc.page_content[:200]}..."
                for doc, score in results
            ]
            with st.expander("Sources"):
                for line in source_lines:
                    st.write(line)
    st.session_state.messages.append({"role": "assistant", "content": reply, "sources": source_lines})