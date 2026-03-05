import faiss
import pickle
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index("vectorstore/faiss.index")
metadata = pickle.load(open("vectorstore/meta.pkl","rb"))

def retrieve_docs(query, k=10):

    embedding = model.encode([query])

    D,I = index.search(embedding,k)

    docs = []

    for idx in I[0]:
        docs.append({
            "text": metadata[idx]["content"],
            "page": metadata[idx]["page"]
        })

    return docs