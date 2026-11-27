import os

# Path of knowledge base folder
knowledge_base_path = "data/knowledge_base"


def load_documents():

    documents = []

    for file_name in os.listdir(knowledge_base_path):

        file_path = os.path.join(
            knowledge_base_path,
            file_name
        )

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

            documents.append({
                "file_name": file_name,
                "content": content
            })

    return documents


docs = load_documents()

print("Total documents loaded:", len(docs))

for doc in docs:
    print("\nFile:", doc["file_name"])
    print(doc["content"][:100])