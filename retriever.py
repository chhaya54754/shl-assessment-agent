import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("catalog.json", "r", encoding="utf-8") as f:
    assessments = json.load(f)

texts = []

for item in assessments:
    text = item["name"] + " " + item["description"]
    texts.append(text)

embeddings = model.encode(texts)

embedding_dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(embedding_dimension)

index.add(np.array(embeddings).astype("float32"))

faiss.write_index(index, "vector_store/shl.index")

with open("vector_store/metadata.json", "w", encoding="utf-8") as f:
    json.dump(assessments, f, indent=4)

print("FAISS index created")


def search_assessments(query, top_k=5):

    index = faiss.read_index("vector_store/shl.index")

    with open("vector_store/metadata.json", "r", encoding="utf-8") as f:
        metadata = json.load(f)

    query_embedding = model.encode([query])

    distances, indices = index.search(
        np.array(query_embedding).astype("float32"),
        top_k
    )

    results = []

    for idx in indices[0]:
        if idx < len(metadata):
            results.append(metadata[idx])

    return results
