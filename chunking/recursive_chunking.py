def recursive_chunk(text, chunk_size=500, chunk_overlap=50):
    try:
        from langchain_text_splitters import RecursiveCharacterTextSplitter
    except ImportError as e:
        raise ImportError(
            "langchain-text-splitters is required for chunking. "
            "Install it with `pip install langchain-text-splitters`"
        ) from e
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len
    )
    return splitter.split_text(text)
