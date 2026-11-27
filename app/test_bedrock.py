import boto3
import json


# Create Bedrock client
bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)


# Prompt for the model
prompt = """
Explain AWS Bedrock in simple words.
"""


# Call the model
response = bedrock.invoke_model(
    modelId="amazon.nova-lite-v1:0",
    body=json.dumps({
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
            "maxTokens": 200,
            "temperature": 0.5
        }
    })
)


# Read response
response_body = json.loads(
    response["body"].read()
)


print(response_body)