import faiss
import numpy as np

def create_faiss_index(dimension):
    return faiss.IndexFlatIP(dimension)

def normalize_embeddings(embeddings):
    norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
    return embeddings / np.maximum(norms, 1e-10)

def add_embeddings_to_index(index, embeddings):
    index.add(np.array(embeddings, dtype=np.float32))
