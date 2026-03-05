import json
import faiss
import pickle
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

chunks = json.load(open("../data/chunks.json"))

texts = [c["content"] for c in chunks]

embeddings = model.encode(texts)

dimension = len(embeddings[0])

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

faiss.write_index(index,"../vectorstore/faiss.index")

pickle.dump(chunks,open("../vectorstore/meta.pkl","wb"))

print("Vector DB built")