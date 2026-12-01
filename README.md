# LLM Practical Portfolio

An individual portfolio of six practical labs on Large Language Models and Generative AI, from classical NLP and a transformer built from scratch to fine-tuning, retrieval-augmented generation and tool-using AI agents. Each lab folder has its own README with the objective, the tasks and implementation, the results and evidence, observations and learning outcomes.

## Labs

| # | Lab | Focus | Key result | Status |
|---|-----|-------|------------|--------|
| 01 | [Machine Learning](Lab-01-Machine-Learning/) | Sentiment analysis with Bag-of-Words, Logistic Regression and a Linear SVM | Accuracy 0.798 (0.818 with bigrams) | Complete |
| 02 | [LLMs in Everyday Life](Lab-02-LLM-Everyday-Life/) | Designing a student spending app, SpendSense, with an LLM as a development partner (pair activity) | Concept, persona, five mock-up screens and a 7-slide presentation | Complete |
| 03 | [Tiny Transformer](Lab-03-Tiny-Transformer/) | A GPT-style language model built in PyTorch and trained on TinyStories | 3.24 million parameters, perplexity 2.27 | Complete |
| 04 | [Fine-Tuning](Lab-04-Fine-Tune/) | QLoRA fine-tuning of Qwen2.5-0.5B-Instruct with TRL | 1.75% of the parameters trained; learned the domain facts but still invented some answers | Complete |
| 05 | [RAG Pipeline](Lab-05-RAG-Pipeline/) | A local RAG chatbot with Ollama, ChromaDB and Streamlit, with PDF upload | 164 chunks from 5 PDFs | Complete |
| 06 | [AI Agents](Lab-06-AI-Agents/) | Tool-calling agents with memory, RAG search and Google Calendar, plus an n8n workflow | Calculator, system tools, SQLite memory, RAG search and calendar events | Complete |

See [Final-Reflection.md](Final-Reflection.md) for a summary of what was learned across the labs.

## Tech Stack

Python 3.12, scikit-learn, NLTK, PyTorch, Hugging Face Transformers, PEFT, TRL, bitsandbytes, LangChain, ChromaDB, Ollama, Streamlit, SQLite, Google Calendar API, n8n and Docker. Labs 3 and 4 were run on Google Colab (Tesla T4 GPU); the other labs ran on a laptop with about 8 GB of RAM.

## Repository Structure

```
LLM-Practical-Portfolio/
├── Lab-01-Machine-Learning/      notebook, data, screenshots
├── Lab-02-LLM-Everyday-Life/     pair activity files, presentation, screenshots
├── Lab-03-Tiny-Transformer/      notebook, results, saved model
├── Lab-04-Fine-Tune/             notebook, results, LoRA adapter
├── Lab-05-RAG-Pipeline/          ingestion, RAG pipeline, Streamlit app, screenshots
├── Lab-06-AI-Agents/             tools, agents, Google Calendar tools, screenshots
├── Appendix/                     signed Generative AI declaration
└── Final-Reflection.md
```

## Running the Labs

Each lab README explains how to run it. Labs 1, 5 and 6 use their own Python environment and a `requirements.txt`. Labs 3 and 4 are notebooks that were run on Google Colab. Labs 5 and 6 need [Ollama](https://ollama.com) with the models `llama3.2:3b` and `qwen3-embedding:0.6b`. The lecture PDFs used in Lab 5 are course material and are not included.

## Use of Generative AI

This portfolio was completed under the **Assisted Work** level of the module's generative AI policy. A generative AI assistant was used to plan and structure the repository and its documentation (A2), to help locate documentation (A4), to improve the language of the written documentation (A5), and to explain concepts and help fix errors (A8). I ran and tested every notebook and script myself, and the results, screenshots and observations come from my own runs. Laboratory 2 was completed as a pair activity.

The student declaration of AI tool use in this assessment is in the [Appendix](Appendix/).

## Author

Imadi Rajapaksha