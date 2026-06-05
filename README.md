# 📄 Modular RAG System (CPU-Friendly)

## Overview

This project is a **Modular Retrieval-Augmented Generation (RAG) System** designed for document understanding and question answering. It allows users to upload PDF or TXT files, extract information from them, perform semantic retrieval, and generate context-aware answers using local Large Language Models (LLMs).

The system is designed to run locally on CPU-based machines and supports both digital and scanned documents through OCR integration.

---

## Features

* 📑 PDF and TXT document support
* 🔍 Semantic Search using Vector Embeddings
* 📚 Retrieval-Augmented Generation (RAG)
* 🖼 OCR support for scanned PDFs using EasyOCR
* ✂ Multiple Chunking Strategies

  * Recursive Chunking
  * Semantic Chunking
* 🧠 Multiple Embedding Models

  * MiniLM
  * BGE-small
* 📊 FAISS Vector Database Integration
* 🔎 Multiple Retrieval Methods

  * Similarity Search
  * Maximal Marginal Relevance (MMR)
* 🤖 Local LLM Support via Ollama

  * TinyLlama
  * Phi-3
  * Mistral
  * Llama 3
* 💻 Fully Offline Execution
* ⚡ CPU-Friendly Architecture

---

## Project Architecture

Document Upload
↓
Text Extraction / OCR
↓
Chunking
↓
Embedding Generation
↓
FAISS Vector Indexing
↓
Semantic Retrieval
↓
Context Generation
↓
Local LLM (Ollama)
↓
Final Answer

---

## Tech Stack

### Frontend

* Streamlit

### Document Processing

* PyPDF2
* EasyOCR

### Embedding Models

* Sentence Transformers
* MiniLM
* BGE-small

### Vector Database

* FAISS

### Retrieval

* Similarity Search
* MMR Retrieval

### LLM Inference

* Ollama
* TinyLlama
* Phi-3
* Mistral
* Llama 3

### Language

* Python

---

## Folder Structure

```text
project/
│
├── chunking/
│   ├── recursive_chunking.py
│   └── semantic_chunking.py
│
├── embeddings/
│   ├── minilm.py
│   └── bge_small.py
│
├── ingestion/
│   ├── easy_ocr.py
│   └── text_extractor.py
│
├── llms/
│   ├── ollama_tinyllama.py
│   ├── ollama_phi3.py
│   ├── ollama_mistral.py
│   └── ollama_llama3.py
│
├── retriever/
│   ├── similarity_retriever.py
│   └── mmr_retriever.py
│
├── vectordb/
│   └── faiss_db.py
│
├── app.py
├── pipeline.py
├── requirements.txt
└── test_full_pipeline.py
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd project
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download and install Ollama:

https://ollama.com

Pull a model:

```bash
ollama pull tinyllama
```

or

```bash
ollama pull phi3
```

or

```bash
ollama pull mistral
```

---

## Run Application

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

---

## How It Works

### Step 1: Document Upload

User uploads a PDF or TXT file.

### Step 2: Text Extraction

* Digital PDFs → Direct text extraction
* Scanned PDFs → EasyOCR

### Step 3: Chunking

The extracted text is split into meaningful chunks.

### Step 4: Embedding Generation

Chunks are converted into vector embeddings using transformer-based embedding models.

### Step 5: Vector Indexing

Embeddings are stored in a FAISS vector index.

### Step 6: Retrieval

Relevant chunks are retrieved using semantic similarity.

### Step 7: Generation

Retrieved context is sent to a local LLM through Ollama.

### Step 8: Response

The LLM generates a context-aware answer based on the retrieved information.

---

## Learning Outcomes

Through this project, I gained practical experience in:

* Retrieval-Augmented Generation (RAG)
* OCR Pipelines
* Semantic Search
* Vector Databases
* Embedding Models
* Large Language Models
* Local AI Deployment
* FAISS Indexing
* Streamlit Application Development
* End-to-End AI System Design

---

## Future Improvements

* Hybrid Retrieval (Keyword + Semantic Search)
* Reranking Models
* Metadata Filtering
* Multi-document Support
* Advanced OCR Pipelines
* Response Evaluation Metrics
* GPU Optimization

---

## Author

Renuka Bashaboina

Built as part of a Generative AI Internship project focused on document intelligence and Retrieval-Augmented Generation systems.

