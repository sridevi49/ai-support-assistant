import os
import numpy as np
from google.genai import Client
from google.genai.types import EmbedContentConfig

client = Client(api_key=os.getenv("GOOGLE_API_KEY"))
EMBED_MODEL = "models/gemini-embedding-001"

def load_docs():
    docs = []
    docs_folder = "docs"
    for filename in os.listdir(docs_folder):
        path = os.path.join(docs_folder, filename)
        with open(path, "r", encoding="utf-8") as f:
            docs.append({"id": filename, "text": f.read()})
    return docs

DOCUMENTS = load_docs()

def embed_docs():
    embeddings = []
    for doc in DOCUMENTS:
        emb = client.models.embed_content(
            model=EMBED_MODEL,
            contents=doc["text"],
            config=EmbedContentConfig()
        )

        # FIX: extract raw float vector
        vector = emb.embeddings[0].values

        embeddings.append({
            "id": doc["id"],
            "text": doc["text"],
            "embedding": vector
        })
    return embeddings

DOC_EMBEDDINGS = embed_docs()

def cosine(a, b):
    a = np.array(a, dtype=float)
    b = np.array(b, dtype=float)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

def retrieve(query, k=3):
    emb = client.models.embed_content(
        model=EMBED_MODEL,
        contents=query,
        config=EmbedContentConfig()
    )

    # FIX: extract raw float vector
    query_emb = emb.embeddings[0].values

    scored = []
    for doc in DOC_EMBEDDINGS:
        score = cosine(query_emb, doc["embedding"])
        scored.append((score, doc))

    scored.sort(reverse=True, key=lambda x: x[0])
    return scored[:k]
