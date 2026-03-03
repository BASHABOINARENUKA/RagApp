def semantic_chunk(text):
    try:
        from langchain_experimental.text_splitter import SemanticChunker
        from langchain_community.embeddings import HuggingFaceEmbeddings
    except ImportError as e:
        raise ImportError(
            "langchain-experimental and langchain-community are required for semantic chunking. "
            "Install them with `pip install langchain-experimental langchain-community`"
        ) from e
    
    embedding_model = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"}
    )
    splitter = SemanticChunker(embedding_model)
    return splitter.split_text(text)
