# Final Reflection

## Overview

Over the module I completed six laboratory activities that moved from classical machine learning to tool-using AI agents. Each activity is documented in its own folder with the code or notebook, screenshots, results and observations.

## Practical knowledge and skills gained

- **Classical NLP and machine learning (Lab 1):** I built a sentiment analysis pipeline with text cleaning, Bag-of-Words features, Logistic Regression and a Linear SVM (accuracy 0.798 and 0.773). I learned that removing stop words can remove negation, and that keeping all words and adding bigrams fixed a failure case and raised accuracy to 0.818.
- **LLMs in everyday life (Lab 2):** I used an LLM as a product-development partner, with a partner, to design a student spending app, and I learned to check its answers against our own experience instead of accepting them.
- **Transformers (Lab 3):** I built a small GPT-style language model in PyTorch (3.24 million parameters), trained it on TinyStories, evaluated it with loss and perplexity (2.27) and compared different numbers of layers, attention heads and training steps.
- **Fine-tuning (Lab 4):** I fine-tuned Qwen2.5-0.5B-Instruct with QLoRA, training only 1.75% of the parameters. The model learned the domain facts, but I also saw it give confident wrong answers on questions it had not seen.
- **Retrieval-augmented generation (Lab 5):** I built a local RAG assistant with Ollama, ChromaDB and Streamlit, with PDF upload, and saw how ambiguous questions and searching all documents together limit the answers.
- **Agents (Lab 6):** I built tool-calling agents with a calculator, system tools, SQLite memory, RAG search and Google Calendar (using OAuth), and ran a simple agent workflow in n8n.

## Challenges and how I handled them

- **Limited hardware:** my laptop has about 8 GB of RAM and no NVIDIA GPU, so I used Google Colab for the GPU labs and small local models for the RAG and agent labs.
- **Debugging:** I fixed a data-type error in QLoRA training (the T4 GPU cannot use bfloat16), network interruptions during large installs, commands that were split when pasted, and files saved in the wrong folder.
- **Unreliable small models:** the agent sometimes reported something different from what its tool returned, which taught me to treat tool results as the evidence.

## What I learned beyond the tasks

- To test models on unseen questions and compare training and validation results, and not trust a single number.
- To read the output critically: a fluent answer is not necessarily a correct one.
- To keep credentials out of version control and to limit what an agent is allowed to do.
- To document each experiment with evidence so that someone else can follow it.

## Next steps

If I continued this work, I would evaluate the RAG assistant with a set of test questions, add embedding-based memory to the agent, clean the encoding errors out of the TinyStories text and test larger models.