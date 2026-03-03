📘 RAG Application (Retrieval-Augmented Generation)

This project is a Retrieval-Augmented Generation (RAG) system that combines document ingestion, chunking, embeddings, vector storage, and LLM-based response generation.
It allows users to upload documents, convert them into embeddings, store them in a vector database, retrieve the most relevant chunks, and generate accurate answers using an LLM.

🚀 Features

📄 Document Ingestion: Supports loading and preprocessing different types of documents.

🔍 Chunking Module: Splits documents into meaningful text chunks for better embedding quality.

🧠 Embeddings Generation: Creates vector embeddings using transformer-based models.

🗂 Vector Database Storage: Stores embeddings for fast retrieval.

🔎 Retriever Engine: Finds the most relevant chunks using similarity search.

🤖 LLM Response Generation: Combines retrieved context with a language model to generate answers.

🧪 Test Scripts: Includes embedding tests and full pipeline tests for validation.

📁 Project Structure
RagApp/
│
├── chunking/             # Splitting documents into smaller chunks
├── embeddings/           # Embedding generation logic
├── ingestion/            # Document ingestion & preprocessing
├── llms/                 # LLM integration for generating responses
├── retriever/            # Vector search & similarity-based retrieval
├── vectordb/             # Vector database setup (FAISS/Chroma/etc.)
├── screenshots/          # Screenshots of application/outputs
│
├── app.py                # Main app for running RAG pipeline
├── pipeline.py           # Combined end-to-end RAG pipeline
├── test_embedding.py     # Tests for embedding generation
├── test_full_pipeline.py # Tests for entire RAG pipeline
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
⚙️ Installation
1️⃣ Clone the repository
git clone https://github.com/BASHABOINARENUKA/RagApp.git
cd RagApp
2️⃣ Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # For Windows: venv\Scripts\activate
3️⃣ Install dependencies
pip install -r requirements.txt
▶️ Running the Application
To run the RAG pipeline
python pipeline.py
To test embeddings
python test_embedding.py
To test the full pipeline
python test_full_pipeline.py
To run the main app
python app.py
🧠 How It Works (Simple Overview)

Ingestion
Loads PDFs/Text files and extracts clean text.

Chunking
Splits long text into token-friendly chunks.

Embeddings
Generates numerical embeddings using transformer models.

VectorDB
Embeddings are stored in a vector database for fast retrieval.

Retriever
Finds the closest matching chunks for a given query.

LLM Generation
Combines retrieved knowledge + LLM to produce final answers.
