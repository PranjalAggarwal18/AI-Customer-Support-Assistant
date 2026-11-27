from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# Load existing vector database
vector_db = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)


# Ask a question
question = "My money was deducted but my order is not confirmed"


# Search similar chunks
results = vector_db.similarity_search(
    question,
    k=3
)


print("Question:")
print(question)


print("\nRelevant Information:")

for result in results:
    print("\n---")
    print(result.page_content)