from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

from split_documents import all_chunks


# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# Extract text from chunks
texts = []

for chunk in all_chunks:
    texts.append(chunk["chunk"])


# Create vector database
vector_db = FAISS.from_texts(
    texts,
    embeddings
)


# Save database locally
vector_db.save_local(
    "faiss_index"
)


print("Vector database created successfully!")
print("Total vectors:", len(texts))