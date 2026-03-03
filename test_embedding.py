#!/usr/bin/env python
from pipeline import _get_maps

# Load maps
OCR_MAP, CHUNKING_MAP, EMBEDDING_MAP, RETRIEVER_MAP, LLM_MAP = _get_maps()

# Test embedding with sample text
try:
    embeddings = EMBEDDING_MAP["MiniLM"](["hello world"])
    print("Embeddings generated successfully")
    print(f"Shape: {embeddings.shape}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
