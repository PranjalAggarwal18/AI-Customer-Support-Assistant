import boto3
import json

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


# -----------------------------
# Load Embeddings + Vector DB
# -----------------------------

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


vector_db = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)


# -----------------------------
# AWS Bedrock Connection
# -----------------------------

bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)


# -----------------------------
# AI Ticket Analyzer Function
# -----------------------------

def analyze_ticket(ticket):

    # Retrieve relevant knowledge
    results = vector_db.similarity_search(
        ticket,
        k=3
    )


    context = ""

    for result in results:
        context += result.page_content + "\n"


    # Create prompt
    prompt = f"""
You are an AI customer support assistant.

Analyze the customer issue and return ONLY valid JSON.

Do not add markdown.
Do not add explanations outside JSON.

Use exactly this format:

{{
    "category": "",
    "priority": "",
    "department": "",
    "response": ""
}}

Rules:
- Use only the information provided in the Knowledge Base.
- Do not create links or information that is not available in the Knowledge Base.
- Keep the response professional and helpful.

Knowledge Base:
{context}

Customer Issue:
{ticket}
"""


    # Call Bedrock
    response = bedrock.invoke_model(
        modelId="amazon.nova-lite-v1:0",
        body=json.dumps(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {
                                "text": prompt
                            }
                        ]
                    }
                ],
                "inferenceConfig": {
                    "maxTokens": 500,
                    "temperature": 0.3
                }
            }
        )
    )


    # Extract response
    response_body = json.loads(
        response["body"].read()
    )


    answer = response_body["output"]["message"]["content"][0]["text"]


    # Convert AI JSON response into Python dictionary
    result = json.loads(answer)


    return result