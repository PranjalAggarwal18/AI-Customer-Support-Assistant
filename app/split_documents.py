from load_documents import load_documents


def split_text(text, chunk_size=100):

    chunks = []

    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)

    return chunks


documents = load_documents()

all_chunks = []

for doc in documents:

    chunks = split_text(doc["content"])

    for chunk in chunks:
        all_chunks.append({
            "file_name": doc["file_name"],
            "chunk": chunk
        })


print("Total chunks created:", len(all_chunks))


for chunk in all_chunks:
    print("\nSource:", chunk["file_name"])
    print(chunk["chunk"])