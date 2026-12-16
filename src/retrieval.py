
import faiss
import numpy as np


def create_vector_store(embeddings):

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index


def search_documents(query_embedding, index, chunks, top_k=3):

    query_embedding = np.array(query_embedding).astype("float32")

    if query_embedding.ndim == 1:
        query_embedding = query_embedding.reshape(1, -1)

    distances, indices = index.search(query_embedding, top_k)

    results = []

    for idx in indices[0]:

        if idx != -1:
            results.append(chunks[idx])

    return results
