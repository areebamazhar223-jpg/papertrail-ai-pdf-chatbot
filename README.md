# Papertrail – AI PDF Chatbot

**Papertrail** is an AI-powered PDF question-answering application built using Retrieval-Augmented Generation (RAG). It allows users to upload PDF documents and ask questions in natural language to receive relevant, context-aware answers with document source references.

## Overview

Papertrail combines document processing, semantic search, and local Large Language Model (LLM) inference to make information retrieval from PDF documents easier.

The application uses a Streamlit frontend, FastAPI backend, FAISS vector database, Hugging Face embeddings, and Ollama-powered Llama 3.2.

## Features

- Upload and process PDF documents
- Ask questions about PDF content in natural language
- Retrieval-Augmented Generation (RAG) pipeline
- Context-aware conversational memory
- Semantic document search
- Relevant PDF source and page references
- Local LLM inference using Ollama
- Clean and responsive Streamlit interface

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend interface |
| FastAPI | Backend API |
| LangChain | RAG pipeline and orchestration |
| Ollama | Local LLM inference |
| Llama 3.2 (3B) | Language model |
| FAISS | Vector database |
| Hugging Face | Text embeddings |
| Sentence Transformers | Embedding model |
| PyPDF | PDF text extraction |

## Project Architecture

```text
                 User
                   |
                   v
           Streamlit Frontend
                   |
                   v
             FastAPI Backend
                   |
                   v
             PDF Processing
                   |
                   v
              Text Splitting
                   |
                   v
          Hugging Face Embeddings
                   |
                   v
             FAISS Vector Store
                   |
                   v
          Relevant Context Retrieval
                   |
                   v
             Ollama (Llama 3.2)
                   |
                   v
             AI Generated Answer
```

## Project Structure

```text
AI-PDF-CHATBOT/
│
├── backend/
│   ├── api/
│   │   └── routes/
│   ├── core/
│   ├── schemas/
│   ├── services/
│   │   ├── pdf_loader.py
│   │   ├── text_splitter.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   └── rag_pipeline.py
│   └── main.py
│
├── frontend/
│   ├── app.py
│   ├── assets/
│   │   └── style.css
│   └── components/
│
├── data/
│   ├── uploads/
│   └── vectorstore/
│
├── .env
├── README.md
└── requirements.txt
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Ollama installed
- Git

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd AI-PDF-CHATBOT
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and Configure Ollama

Download Ollama:

https://ollama.com/

Pull the required model:

```bash
ollama pull llama3.2:3b
```

### 6. Start the Backend

```bash
python -m uvicorn backend.main:app --reload
```

Backend API:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

### 7. Start the Frontend

Open a second terminal, activate the virtual environment, and run:

```bash
python -m streamlit run frontend/app.py
```

Frontend application:

http://localhost:8501

## How It Works

1. The user uploads a PDF document.
2. PyPDF extracts text from the PDF.
3. LangChain splits the extracted text into smaller chunks.
4. Hugging Face Sentence Transformers generates embeddings.
5. FAISS stores the embeddings for efficient similarity search.
6. The user submits a question through the chatbot.
7. The retriever finds relevant document chunks.
8. The retrieved context is passed to the local Llama 3.2 model through Ollama.
9. The model generates a context-aware answer.
10. Papertrail displays the answer along with relevant document source references.

## Future Improvements

- Reliable support for multiple PDF documents
- Improved retrieval accuracy and ranking
- Enhanced conversational memory
- Advanced document management
- Cloud deployment
- Additional document formats

## Author

Developed as an AI-powered document intelligence project using Python, LangChain, FastAPI, Streamlit, FAISS, and Ollama.

---

**Papertrail – Making PDF document interaction smarter with AI.**