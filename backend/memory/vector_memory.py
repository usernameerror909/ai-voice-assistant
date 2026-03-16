from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Embedding dimension
dimension = 384

# FAISS index
index = faiss.IndexFlatL2(dimension)

# Store memory texts
memory_texts = []


def store_memory(text):
    embedding = model.encode([text])
    embedding = np.array(embedding).astype("float32")

    index.add(embedding)
    memory_texts.append(text)


def search_memory(query, top_k=3):

    if len(memory_texts) == 0:
        return []

    query_embedding = model.encode([query])
    query_embedding = np.array(query_embedding).astype("float32")

    distances, indices = index.search(query_embedding, top_k)

    results = []

    for i in indices[0]:
        if i < len(memory_texts):
            results.append(memory_texts[i])

    return results