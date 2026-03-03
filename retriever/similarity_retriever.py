import numpy as np

def similarity_retrieve(index, query_embedding, chunks, embeddings_all, k=4):
    distances, indices = index.search(
        np.array([query_embedding], dtype=np.float32), k
    )
    return [chunks[i] for i in indices[0] if i < len(chunks)]
