def get_bge_small_embeddings(texts):
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError as e:
        raise ImportError(
            "sentence-transformers is required for embeddings. "
            "Install it with `pip install sentence-transformers`"
        ) from e
    
    model = SentenceTransformer("BAAI/bge-small-en-v1.5")
    return model.encode(texts, convert_to_numpy=True)
