import os


def _get_maps():
    """Lazy load all the maps to avoid import errors at startup."""
    from ingestion.easy_ocr import extract_with_easyocr
    from ingestion.text_extractor import extract_text_from_pdf, extract_text_from_txt
    from chunking.recursive_chunking import recursive_chunk
    from chunking.semantic_chunking import semantic_chunk
    from embeddings.minilm import get_minilm_embeddings
    from embeddings.bge_small import get_bge_small_embeddings
    from vectordb.faiss_db import create_faiss_index, add_embeddings_to_index, normalize_embeddings
    from retriever.similarity_retriever import similarity_retrieve
    from retriever.mmr_retriever import mmr_retrieve
    from llms.ollama_mistral import generate_with_mistral
    from llms.ollama_llama3 import generate_with_llama3
    from llms.ollama_tinyllama import generate_with_tinyllama
    from llms.ollama_phi3 import generate_with_phi3

    OCR_MAP = {
        "EasyOCR": extract_with_easyocr,
    }

    CHUNKING_MAP = {
        "Recursive": recursive_chunk,
        "Semantic": semantic_chunk
    }

    EMBEDDING_MAP = {
        "MiniLM": get_minilm_embeddings,
        "BGE-small": get_bge_small_embeddings
    }

    RETRIEVER_MAP = {
        "Similarity": similarity_retrieve,
        "MMR": mmr_retrieve
    }

    LLM_MAP = {
        "mistral": generate_with_mistral,
        "llama3": generate_with_llama3,
        "tinyllama": generate_with_tinyllama,
        "phi3": generate_with_phi3
    }

    return OCR_MAP, CHUNKING_MAP, EMBEDDING_MAP, RETRIEVER_MAP, LLM_MAP


def detect_file_type(file):
    from ingestion.text_extractor import extract_text_from_pdf
    
    ext = os.path.splitext(file.name)[1].lower()
    file.seek(0)

    if ext == ".pdf":
        text = extract_text_from_pdf(file)
        file.seek(0)
        return "scanned" if len(text.strip()) < 50 else "text_pdf"

    elif ext == ".txt":
        return "txt"

    raise ValueError("Unsupported file type")


def run_rag_pipeline(file, ocr_choice, chunking_choice,
                     embedding_choice, retriever_choice,
                     llm_choice, question):
    import numpy as np
    from ingestion.text_extractor import extract_text_from_pdf, extract_text_from_txt
    from vectordb.faiss_db import create_faiss_index, add_embeddings_to_index, normalize_embeddings

    # Get lazy-loaded maps
    OCR_MAP, CHUNKING_MAP, EMBEDDING_MAP, RETRIEVER_MAP, LLM_MAP = _get_maps()

    file_type = detect_file_type(file)
    file.seek(0)

    # Text Extraction
    if file_type == "scanned":
        text = OCR_MAP[ocr_choice](file)
    elif file_type == "text_pdf":
        text = extract_text_from_pdf(file)
    else:
        text = extract_text_from_txt(file)

    if not text.strip():
        raise Exception("No text extracted from document.")

    # Chunking
    chunks = CHUNKING_MAP[chunking_choice](text)

    if not chunks:
        raise Exception("Chunking produced no segments.")

    # Embeddings
    embed_func = EMBEDDING_MAP[embedding_choice]
    embeddings = embed_func(chunks)
    embeddings = normalize_embeddings(embeddings)

    # FAISS
    dim = embeddings.shape[1]
    index = create_faiss_index(dim)
    add_embeddings_to_index(index, embeddings)

    # Query embedding
    query_embedding = embed_func([question])[0]
    query_embedding = normalize_embeddings(np.array([query_embedding]))[0]

    retrieve_func = RETRIEVER_MAP[retriever_choice]
    context_chunks = retrieve_func(index, query_embedding, chunks, embeddings)

    context = "\n\n".join(context_chunks)

    # LLM
    generate_func = LLM_MAP[llm_choice]
    answer = generate_func(context, question)

    del index
    del embeddings

    return answer, context
