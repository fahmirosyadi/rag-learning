📄 README.md
# RAG-Learning

A modular Retrieval-Augmented Generation (RAG) chatbot built with Python and LlamaIndex.

This project demonstrates a clean, production-style architecture for building a local RAG system with streaming responses.

---

## 🚀 Features

- Modular RAG architecture
- Streaming LLM responses
- Custom chunking pipeline
- Embeddings + retrieval separation
- Clean project structure
- Virtual environment support
- Git-ready setup

---

## 📁 Project Structure

```
RAG-LEARNING
│
├── app/
│ ├── chat/ # Chat interface logic
│ ├── chunking/ # Text splitting strategies
│ ├── config/ # Settings & configuration
│ ├── embeddings/ # Embedding models
│ ├── generation/ # LLM generation logic
│ ├── ingestion/ # Document loading pipeline
│ ├── retrieval/ # Vector retrieval logic
│ └── state/ # Conversation state
│
├── data/ # Source documents
├── scripts/ # Utility scripts
├── tests/ # Unit tests
├── main.py # Entry point
└── README.md
```

---

## ⚙️ Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/fahmirosyadi/rag-learning.git
cd rag-learning
```
2️⃣ Create virtual environment

`python -m venv .venv`

Activate it:

Windows

`.venv\Scripts\activate`

Mac/Linux

`source .venv/bin/activate`

3️⃣ Install dependencies

`pip install -r requirements.txt`

## ▶️ Run the Application

`python main.py`

## 🧠 How It Works

Documents are ingested from /data

Text is chunked

Embeddings are generated

Vector retrieval finds relevant context

LLM generates streamed responses

## 🛠 Technologies Used

Python

LlamaIndex

Local LLM (Ollama)

Vector search

## 📌 Goals of This Project

Learn RAG architecture deeply

Understand modular backend design

Build a production-style AI system

Experiment with retrieval strategies

## 📈 Future Improvements

Add memory support

Add evaluation metrics

Add web UI (FastAPI / Streamlit)

Add Docker support

Add logging & monitoring