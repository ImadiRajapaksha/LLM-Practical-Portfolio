# Lab 05: Retrieval-Augmented Generation (RAG) Pipeline

## Laboratory Session

**Lab 05: RAG Pipeline.** Building a local question-answering assistant over PDF documents with Ollama, ChromaDB, LangChain and Streamlit.

## Objective

To build a complete RAG application that runs on a laptop: read PDF documents, split them into chunks, embed and store them in a vector database, retrieve the chunks most relevant to a question, and let a local language model answer using only that context. The application also has a chat window where users can upload their own PDFs. The knowledge base for this lab is the five lecture note PDFs of the module (Weeks 1 to 5).

The group activity in the lab sheet (advanced RAG architectures) was not part of this individual portfolio.

## Tasks and Implementation

- **Code:** [`ingest.py`](ingest.py) (build the knowledge base), [`rag_pipeline.py`](rag_pipeline.py) (retrieve and answer), [`app.py`](app.py) (Streamlit chat window)
- **Dependencies:** [`requirements.txt`](requirements.txt)
- **Evidence:** [`screenshots/`](screenshots/)
- **Models (via Ollama):** Llama 3.2 3B for answers and Qwen3 Embedding 0.6B for embeddings
- **Vector database:** ChromaDB, stored locally
- **Not included in the repository:** the lecture PDFs (course material) and the generated `chroma_db` folder

| # | Lab task | What was done |
|---|----------|---------------|
| 1 | Set up the Python environment | Created a virtual environment (`rag_env`) with Python 3.12 and installed LangChain, ChromaDB, Streamlit, PyMuPDF and the Ollama and Chroma integrations |
| 2 | Install the models | Installed Ollama and pulled `llama3.2:3b` (2.0 GB) and `qwen3-embedding:0.6b` (639 MB); checked the service at `localhost:11434` |
| 3 | Build the ingestion script | `ingest.py` reads each PDF page with PyMuPDF, splits the text into chunks of 800 characters with an overlap of 150, embeds them with Qwen3 Embedding and stores them in ChromaDB with the file name and page number; files that are already stored are skipped |
| 4 | Build the RAG pipeline | `rag_pipeline.py` retrieves the 4 closest chunks for a question and sends them with the question to Llama 3.2 3B. The prompt tells the model to answer only from the context and to say so when the answer is not there |
| 5 | Build a chat window | `app.py` is a Streamlit chat app with streamed answers and an expandable **Sources** section showing the file, page and match distance of each retrieved chunk |
| 6 | Task: read more PDFs and allow uploads | The sidebar lets the user upload several PDFs at once, add all PDFs in the `data` folder, see which documents are in the knowledge base and change how many chunks are retrieved |

**How to run it:**
```
py -3.12 -m venv rag_env
.\rag_env\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
python ingest.py          # reads the PDFs in the data folder
python rag_pipeline.py    # question and answer in the terminal
streamlit run app.py      # chat window at http://localhost:8501
```

## Results and Evidence

**Environment and models:**

| Environment check | Installed models | Ollama running |
|---|---|---|
| <img src="screenshots/01-environment-setup.png" width="300"> | <img src="screenshots/02-ollama-models.png" width="300"> | <img src="screenshots/03-ollama-running.png" width="300"> |

**Ingestion:** the five lecture PDFs produced **164 chunks** in total.

| PDF | Chunks |
|-----|-------:|
| Week-1.pdf | 37 |
| Week-2.pdf | 21 |
| Week-3.pdf | 33 |
| Week-4.pdf | 42 |
| Week-5.pdf | 31 |

![Ingestion output](screenshots/04-ingest-output.png)

**Terminal pipeline:** the question "What is NLP?" was answered with "According to the context, NLP stands for Natural Language Processing." The four retrieved chunks came from Week-1.pdf (pages 5, 6 and 7) and Week-2.pdf (page 2), with distances between 0.727 and 0.838.

![Terminal pipeline](screenshots/05-rag-pipeline-cli.png)

**Streamlit chat window:**

| Knowledge base in the sidebar | Answer with sources | Uploading a PDF | Answer after the upload |
|---|---|---|---|
| <img src="screenshots/06-streamlit-knowledge-base.png" width="230"> | <img src="screenshots/07-streamlit-answer.png" width="230"> | <img src="screenshots/08-upload-pdf.png" width="230"> | <img src="screenshots/09-upload-answer.png" width="230"> |

- **Vague question:** the question "Topic?" returned "I couldn't find the topic in the provided context." The two closest chunks came from Week-4.pdf (page 19, distance 0.697) and Week-3.pdf (page 6, distance 0.768).
- **Upload task:** Lab Sheet-1.pdf (2 chunks) and Lab Sheet-2.pdf (9 chunks) were uploaded and added to the knowledge base, and they appear in the **Documents available** list.
- **Question after the upload:** "What are the tasks in this lab sheet?" produced an answer that listed the birthday-party prompts exercise and the NLP-in-action exercise. Both came from the lecture slides (Week-4.pdf, page 19, and Week-1.pdf, page 6), not from the uploaded lab sheet. The distances were between 0.955 and 0.994.

## Observations

- **Grounded answers:** the assistant answers from the retrieved chunks and shows its sources, so each answer can be checked against the page it came from. The prompt also makes it admit when the context does not contain the answer, which it did for the vague question.
- **Match distance as a signal:** in these tests, a clear question gave close matches (0.73 to 0.84) while the vague questions gave distances of 0.70 to 0.99 with unrelated chunks. A distance on its own is not a reliable quality measure, because the vague "Topic?" question also matched at 0.697, but a high distance in the 0.95 to 0.99 range went with a poor match.
- **Uploaded PDFs are searched together with everything else:** after the upload, the app searched all documents at once. The question "this lab sheet" gives the retriever no way to know which document is meant, so it retrieved lecture slides that also contain exercises. The upload itself worked (the PDF was indexed into chunks), but the answer did not use it. Letting the user choose which documents to search would fix this.
- **Short answer to a broad question:** "What is NLP?" was answered only with the meaning of the acronym, although the slides contain more. Retrieving only 4 chunks and the low temperature (0.1) keep answers short and focused but can leave out detail.
- **Slides as source material:** lecture slides contain little text per page, so each page became one chunk. Retrieval works at slide level and cannot combine information that is spread over several slides unless several are retrieved.
- **Local models and hardware:** the whole pipeline ran offline on a laptop with about 8 GB of RAM, using a 3 billion parameter model, so it is slower than hosted models and limited to a 4,096-token context window.
- **Challenges:** several package downloads were interrupted by the network and had to be resumed, and a long install command was split into two lines when pasted, so the second half had to be run again. `sentence-transformers` from the lab sheet's install list was not needed, because the embeddings are produced by Ollama. PDFs are read with PyMuPDF directly instead of through a LangChain loader to keep the page numbers in the metadata.

## Learning Outcomes

- Understood the stages of a RAG pipeline: loading, chunking, embedding, storing, retrieving and generating.
- Built a document question-answering application with local models, a vector database and a web interface.
- Learned how chunk size, the number of retrieved chunks and the prompt affect answers.
- Saw how source citations make answers checkable, and how grounding in the documents makes the model admit when it does not know.
- Identified limitations of basic RAG, such as ambiguous questions, searching all documents together and slide-sized chunks.