def get_minilm_embeddings(texts):
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError as e:
        raise ImportError(
            "sentence-transformers is required for embeddings. "
            "Install it with `pip install sentence-transformers`"
        ) from e
    
    model = SentenceTransformer("all-MiniLM-L6-v2")
    return model.encode(texts, convert_to_numpy=True)
