# 📚 ollama-study-bot

> A fully local AI-powered study assistant — no API keys, no cloud, no data leaks.  
> Upload your course PDFs, chat with them, generate MCQs, and create revision sheets — all running on your machine.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)
![LangChain](https://img.shields.io/badge/LangChain-0.3-green?style=flat-square)
![Ollama](https://img.shields.io/badge/Ollama-local-orange?style=flat-square)
![Gradio](https://img.shields.io/badge/Gradio-UI-purple?style=flat-square)
![FAISS](https://img.shields.io/badge/FAISS-VectorStore-red?style=flat-square)

---

## 📌 Table of Contents

- [What is this project?](#what-is-this-project)
- [Why this stack?](#why-this-stack)
- [Architecture](#architecture)
- [Project structure](#project-structure)
- [How RAG works here](#how-rag-works-here)
- [Installation](#installation)
- [Usage](#usage)
- [Features](#features)
- [Deployment](#deployment)
- [Roadmap](#roadmap)
- [Contributing](#contributing)

---

## What is this project?

**ollama-study-bot** is a Retrieval-Augmented Generation (RAG) application that lets you:

- Upload any PDF course or textbook
- Ask questions about the content in natural language
- Generate multiple-choice questions (MCQs) automatically
- Create structured revision sheets from your documents

Everything runs **100% locally** on your machine using [Ollama](https://ollama.com). No OpenAI API key. No data sent to any server. Your documents stay yours.

---

## Why this stack?

Every technology in this project was chosen deliberately:

| Technology | Role | Why this choice |
|---|---|---|
| **Ollama** | LLM runtime | Runs Mistral locally — no API key, no cost, no data leaks |
| **Mistral 7B** | Language model | Best open-source model for instruction-following at this size |
| **nomic-embed-text** | Embedding model | Fast, accurate local embeddings — designed for RAG workloads |
| **FAISS** | Vector store | Created by Meta, blazing fast similarity search, runs fully in-memory |
| **LangChain** | Orchestration | Industry standard for chaining LLMs, retrievers, and prompts |
| **Gradio** | UI framework | Build a full web interface in pure Python — no frontend knowledge needed |
| **PyPDF** | PDF parsing | Lightweight and reliable PDF text extraction |
| **Python venv** | Environment | Keeps dependencies isolated from system Python |

**Why not use OpenAI or a cloud LLM?**  
Because students often work with sensitive notes, medical courses, legal materials, or proprietary content. Keeping everything local is not just a technical choice — it's a privacy-first philosophy.

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                        USER                             │
│                   (Gradio browser UI)                   │
└───────────────────────┬─────────────────────────────────┘
                        │
            ┌───────────▼───────────┐
            │        app.py         │
            │   (Gradio Interface)  │
            └──┬──────┬──────┬──────┘
               │      │      │
        ┌──────▼──┐ ┌─▼───┐ ┌▼──────────┐
        │ingest.py│ │rag_ │ │prompts.py  │
        │         │ │chain│ │            │
        │PDF→Chunks│ │.py  │ │RAG / QCM  │
        └──────┬──┘ └──┬──┘ │Fiche temps│
               │       │    └────────────┘
        ┌──────▼──┐    │
        │vector_  │    │
        │store.py │◄───┘
        │         │
        │  FAISS  │
        └──────┬──┘
               │
        ┌──────▼──┐
        │  llm.py │
        │         │
        │ Ollama  │
        │ Mistral │
        └─────────┘
```

**Data flow:**

1. User uploads a PDF → `ingest.py` loads and splits it into chunks
2. Each chunk is embedded by `nomic-embed-text` via Ollama → stored in FAISS (`vector_store.py`)
3. User asks a question → FAISS retrieves the 4 most relevant chunks
4. Chunks + question are injected into a prompt → sent to Mistral via `llm.py`
5. Mistral generates a grounded answer → displayed in Gradio

---

## Project Structure

```
ollama-study-bot/
│
├── README.md                   # This file
├── requirements.txt            # Python dependencies
├── .gitignore                  # Excludes data/, vectorstore/, venv/
│
├── data/                       # Your PDFs go here (git-ignored)
│   └── your_course.pdf
│
├── vectorstore/                # FAISS index saved here (git-ignored)
│   ├── index.faiss
│   └── index.pkl
│
├── src/
│   ├── __init__.py
│   ├── ingest.py               # PDF loading + text chunking
│   ├── vector_store.py         # FAISS creation, saving, loading
│   ├── llm.py                  # Ollama + Mistral configuration
│   ├── rag_chain.py            # LangChain chains (chat, MCQ, sheet)
│   └── prompts.py              # All prompt templates
│
└── app.py                      # Gradio UI entry point
```

---

## How RAG works here

**RAG (Retrieval-Augmented Generation)** solves a fundamental problem: LLMs don't know your specific course content. RAG bridges this gap in 3 steps:

### Step 1 — Indexing (done once per document)
```
PDF → text pages → chunks (500 chars) → embeddings (vectors) → FAISS index
```
Each chunk is converted to a 768-dimensional vector that captures its semantic meaning. FAISS stores all these vectors for fast lookup.

### Step 2 — Retrieval (at query time)
```
User question → embedding → FAISS similarity search → top 4 chunks
```
The question is embedded using the same model. FAISS finds the 4 chunks whose vectors are closest to the question vector — these are the most semantically relevant passages.

### Step 3 — Generation
```
[top 4 chunks] + [user question] → Mistral → grounded answer
```
The prompt explicitly tells Mistral to only answer from the provided context, which prevents hallucinations and keeps answers grounded in your actual course material.

---

## Installation

### Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com) installed and running
- Git

### 1. Clone the repo

```bash
git clone https://github.com/idriss-aaidoun/ollama-study-bot.git
cd ollama-study-bot
```

### 2. Pull the required Ollama models

```bash
ollama pull mistral
ollama pull nomic-embed-text
```

### 3. Create and activate a virtual environment

```bash
# Windows
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# macOS / Linux
python -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
pip install langchain-text-splitters
```

### 5. Launch the app

```bash
python app.py
```

Open your browser at **http://localhost:7860**

---

## Usage

### Upload a PDF
1. Go to the **📄 Upload** tab
2. Select your PDF course file
3. Click **Indexer le document**
4. Wait for the confirmation message

### Chat with your course
1. Go to the **💬 Chat** tab
2. Ask any question about the content
3. The bot answers using only your document

### Generate an MCQ
1. Go to the **📝 QCM** tab
2. Click **Générer un QCM**
3. Get 5 multiple-choice questions from your course automatically

### Generate a revision sheet
1. Go to the **🗂️ Fiche de révision** tab
2. Click **Générer la fiche**
3. Get a structured summary with key concepts and definitions

---

## Features

- [x] PDF ingestion and chunking
- [x] Local embeddings with nomic-embed-text
- [x] FAISS vector store (persisted on disk)
- [x] RAG chat grounded in your documents
- [x] Automatic MCQ generation
- [x] Automatic revision sheet generation
- [x] 100% local — no internet required after setup
- [ ] Multi-PDF support
- [ ] Export MCQ to `.txt`
- [ ] Display source chunks in chat
- [ ] Choose Ollama model from UI
- [ ] Support `.txt` and `.md` files

---

## Deployment

This project is designed to run **locally**. There is no cloud deployment by design (your documents stay private). Here are your options:

### Option 1 — Local (default)
Just run `python app.py`. Gradio serves the UI at `http://localhost:7860`.

### Option 2 — Share on your local network
```python
# In app.py, change the last line to:
app.launch(server_name="0.0.0.0", server_port=7860)
```
Other devices on your Wi-Fi can then access the app via your local IP (e.g. `http://192.168.1.x:7860`).

### Option 3 — Gradio public share link (temporary)
```python
app.launch(share=True)
```
Gradio creates a temporary public URL (valid 72h). Note: your documents would be transmitted through Gradio's relay server — not recommended for sensitive content.

### Option 4 — Self-hosted server
Deploy on any Linux machine that has Ollama installed. Use `screen` or `tmux` to keep it running:
```bash
screen -S studybot
python app.py
# Ctrl+A then D to detach
```

### What is NOT recommended
- Deploying on Hugging Face Spaces (requires cloud GPU, can't run Ollama)
- Deploying on Render/Railway free tiers (not enough RAM for Mistral 7B)

---

## Roadmap

| Version | Features |
|---|---|
| v0.1.0 | Core RAG pipeline, Gradio UI, MCQ, revision sheet |
| v0.2.0 | Multi-PDF support, export to .txt, source display |
| v0.3.0 | Model selector in UI, chunk size slider |
| v0.4.0 | "Interrogation mode" — bot quizzes the user |
| v1.0.0 | Support .txt/.md, CHANGELOG, full test suite |

---

## Contributing

Contributions are welcome. To contribute:

1. Fork the repository
2. Create a branch: `git checkout -b feat/your-feature`
3. Commit your changes: `git commit -m "feat: description"`
4. Push: `git push origin feat/your-feature`
5. Open a Pull Request

Please follow [Conventional Commits](https://www.conventionalcommits.org/) for commit messages.

---

## License

MIT License — free to use, modify, and distribute.

---

<div align="center">
  Built with ❤️ by <a href="https://github.com/idriss-aaidoun">idriss-aaidoun</a> — fully local, fully yours.
</div>
