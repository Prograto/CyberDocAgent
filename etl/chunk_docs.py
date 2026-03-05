import json

def chunk_docs():

    pages = json.load(open("../data/pages.json"))

    chunks = []

    chunk_size = 1200

    for page in pages:

        text = page["text"]

        for i in range(0,len(text),chunk_size):

            chunk = text[i:i+chunk_size]

            chunks.append({
                "content": chunk,
                "page": page["page"]
            })

    json.dump(chunks,open("../data/chunks.json","w"))

    print("Chunks created")


if __name__ == "__main__":
    chunk_docs()