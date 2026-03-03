import numpy as np

def mmr_retrieve(index, query_embedding, chunks, embeddings_all,
                 lambda_mult=0.5, k=4):

    selected = []
    remaining = list(range(len(chunks)))
    query_emb = np.array(query_embedding)

    while len(selected) < k and remaining:
        scores = np.dot(embeddings_all[remaining], query_emb)

        if selected:
            selected_emb = embeddings_all[selected]
            diversity = np.max(
                np.dot(embeddings_all[remaining], selected_emb.T), axis=1
            )
        else:
            diversity = np.zeros(len(remaining))

        mmr_scores = scores - lambda_mult * diversity
        best_idx = remaining[np.argmax(mmr_scores)]

        selected.append(best_idx)
        remaining.remove(best_idx)

    return [chunks[i] for i in selected]
