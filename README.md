# 🤖 AI Customer Support Ticket Resolution Assistant

An AI-powered customer support ticket resolution system built using **Retrieval Augmented Generation (RAG), FAISS Vector Search, LangChain, AWS Bedrock, and Streamlit**.

The application analyzes customer issues, retrieves relevant information from internal knowledge bases, classifies tickets, predicts priority levels, assigns departments, and generates context-aware responses using Generative AI.

---

# 🚀 Project Overview

Customer support teams handle thousands of repetitive queries related to:

- Account issues
- Payment failures
- Refund requests
- Shipping problems

This project automates first-level customer support using **Generative AI + RAG architecture** by grounding responses with company-specific knowledge.

Instead of generating random answers, the system retrieves relevant documents from the knowledge base and provides accurate, context-aware responses.

---

# 🏗️ Architecture

```
Customer Query
       |
       ↓
Streamlit Web Application
       |
       ↓
Sentence Transformer Embeddings
       |
       ↓
FAISS Vector Database
       |
       ↓
Semantic Similarity Search
       |
       ↓
Retrieved Knowledge Context
       |
       ↓
AWS Bedrock (Amazon Nova Lite)
       |
       ↓
Structured AI Response
       |
       ↓
Ticket History Storage
```

---

# ✨ Features

## AI Capabilities

✅ Customer issue understanding  
✅ Ticket category classification  
✅ Priority prediction  
✅ Department assignment  
✅ Context-aware response generation  

## RAG Pipeline

✅ Document ingestion  
✅ Text chunking  
✅ Embedding generation  
✅ Vector similarity search  
✅ Knowledge-grounded responses  

## Application

✅ Interactive Streamlit UI  
✅ Real-time ticket analysis  
✅ Automated customer responses  
✅ Ticket history tracking  

---

# 🛠️ Technology Stack

## Generative AI

- AWS Bedrock
- Amazon Nova Lite

## RAG Components

- LangChain
- FAISS
- Sentence Transformers

## Application

- Python
- Streamlit

## AWS Services

- Amazon Bedrock Runtime
- AWS IAM

---

# 🔄 How It Works

### 1. Customer Input

The user enters a customer issue through the Streamlit interface.

Example:

```
My payment was deducted but my order is not confirmed
```

---

### 2. Knowledge Retrieval

The customer query is converted into embeddings using a Sentence Transformer model.

FAISS searches the knowledge base and retrieves the most relevant information.

---

### 3. Context Augmentation

The retrieved documents are combined with the customer query and sent to AWS Bedrock.

---

### 4. AI Response Generation

Amazon Nova Lite generates:

- Ticket Category
- Priority Level
- Department
- Customer Response

---

### 5. Ticket Logging

Each analyzed ticket is stored for future tracking and analysis.

---

# 📂 Project Structure

```
ai-customer-support-ticket-assistant

│
├── app
│   ├── streamlit_app.py
│   ├── rag_chatbot.py
│   ├── ticket_logger.py
│   ├── create_vector_db.py
│   ├── load_documents.py
│   ├── split_documents.py
│   └── test_bedrock.py
│
├── data
│   └── knowledge_base
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

---

# ⚙️ Installation & Setup

## Clone Repository

```bash
git clone <repository-url>
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Configure AWS Credentials

Configure AWS CLI:

```bash
aws configure
```

Required:

- AWS Access Key
- AWS Secret Access Key
- AWS Region

Example:

```
us-east-1
```

---

# ▶️ Run Application

Start Streamlit:

```bash
streamlit run app/streamlit_app.py
```

The application will open in your browser.

---

# 📸 Demo Screenshots

## Customer Support Interface

![Customer Support UI](screenshots/ui.png.jpeg)


## AI Ticket Analysis

![AI Ticket Analysis](screenshots/ticket-analysis.png.jpeg)


## Ticket History Tracking

![Ticket History](screenshots/ticket-history.png.jpeg)

---

# 🎯 Learning Outcomes

This project demonstrates practical implementation of:

- Retrieval Augmented Generation (RAG)
- Vector databases
- Embeddings
- Large Language Model integration
- AWS Bedrock APIs
- Prompt engineering
- AI application development

---

# 🔮 Future Improvements

- Integrate with Zendesk / ServiceNow
- Replace CSV storage with Amazon DynamoDB
- Add authentication
- Deploy using AWS serverless architecture
- Add support analytics dashboard

---

# 👩‍💻 Author

Built as an end-to-end Generative AI project demonstrating RAG-based AI application development using AWS Bedrock.
