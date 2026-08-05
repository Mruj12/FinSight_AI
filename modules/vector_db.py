import faiss
import numpy as np


def create_vector_db(embeddings):

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(
        embeddings.astype("float32")
    )

    return index



def search(index, chunks, embeddings, query_embedding):

    distances, indices = index.search(
        query_embedding.astype("float32"),
        3
    )

    results = []

    for idx in indices[0]:
        results.append(chunks[idx])

    return results