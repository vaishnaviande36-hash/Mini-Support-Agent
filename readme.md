#  Mini Support Agent

An AI-powered customer support assistant built using Python, Streamlit, LangChain, ChromaDB, and Google Gemini.

This application intelligently routes user queries to either a CSV Order Database for order-related questions or a Retrieval-Augmented Generation (RAG) pipeline for company policy questions.

#  Project Overview

The Mini Support Agent simulates a real-world customer support chatbot for an e-commerce platform.

It can:

-  Retrieve customer order details from a CSV database
-  Answer company policy questions using                Retrieval-Augmented Generation (RAG)
-  Generate natural language responses using Google Gemini
-  Provide an interactive web interface with Streamlit

#  Features

# Order Management

- Search orders by Order ID
- View customer details
- View purchased product
- Check delivery status
- View payment method
- View order amount

Example:

Show ORD1001

Output:

Order ID: ORD1001
Customer: Ananya Rao
Product: Wireless Earbuds X200
Status: Delivered
Amount: ₹2499
Payment: UPI

---

# RAG-Based Question Answering

The assistant answers company policy questions using knowledge stored in Markdown files.

Example questions:

- What is your return policy?
- How long does shipping take?
- Which payment methods are accepted?
- How can I contact customer support?

---

#  Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend Development |
| Streamlit | Web Application |
| LangChain | RAG Pipeline |
| ChromaDB | Vector Database |
| Google Gemini 2.5 Flash | Large Language Model |
| Google Embeddings | Text Embeddings |
| Pandas | CSV Processing |
| Python Dotenv | API Key Management |


#  Project Structure

```
mini_support_agent/
│
├── app.py
├── router.py
├── rag.py
├── csv_agent.py
├── create_db.py
├── requirements.txt
├── README.md
├── .env
│
├── data/
│   ├── orders.csv
│   ├── shipping_policy.md
│   ├── payment_and_pricing.md
│   ├── returns_and_refunds.md
│   └── account_and_support.md
│
└── db/
```

---

#  Installation

# Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/mini-support-agent.git
cd mini-support-agent
```
# Step 2: Create Virtual Environment

Windows

```bash
python -m venv venv
```
Activate

```bash
venv\Scripts\activate
```
# Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```
# Step 4: Configure API Key

Create a file named `.env`

```
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```
# Step 5: Create Vector Database

```bash
python create_db.py
```
This command reads all Markdown documents, splits them into chunks, generates embeddings, and stores them in ChromaDB.

# Step 6: Run the Application

```bash
python -m streamlit run app.py
```

Open:

http://localhost:8501


#  Project Workflow


                 User Question
                      │
                      ▼
              Streamlit Interface
                      │
                      ▼
                Query Router
          ┌───────────┴───────────┐
          │                       │
          ▼                       ▼
    Order ID Found?           No Order ID
          │                       │
          ▼                       ▼
      CSV Agent                 RAG
          │                 Similarity Search
          │                       │
          ▼                       ▼
     Order Details         Google Gemini
          │                       │
          └───────────┬───────────┘
                      ▼
                Final Response


# Components

# app.py

Creates the Streamlit user interface.

Responsibilities:

- User input
- Ask button
- Display responses
- Handle errors

# router.py

Acts as the decision-maker.

Responsibilities:

- Detect Order IDs
- Route order queries to CSV Agent
- Route policy questions to RAG

# csv_agent.py

Handles CSV operations.

Responsibilities:

- Load orders.csv
- Search orders
- Return matching order details

# rag.py

Handles Retrieval-Augmented Generation.

Responsibilities:

- Load documents
- Create embeddings
- Build ChromaDB
- Retrieve relevant documents
- Query Google Gemini

# create_db.py

Creates the vector database.

Responsibilities:

- Read Markdown files
- Split documents
- Generate embeddings
- Store vectors in ChromaDB

# Knowledge Base

The RAG system uses the following documents:

- shipping_policy.md
- payment_and_pricing.md
- returns_and_refunds.md
- account_and_support.md

# Dataset

The application uses:

orders.csv

Columns:

- order_id
- customer_name
- product
- category
- amount_inr
- order_date
- status
- payment_method
- pincode

#  Sample Queries

# Order Queries

Show ORD1001

Track ORD1008

Status of ORD1014

Show ORD1020

# RAG Queries

What is the return policy?

How long does shipping take?

Which payment methods are accepted?

How do I contact customer support?

Can I cancel my order? 

# ScreenShots of assignment
<img width="805" height="461" alt="image" src="https://github.com/user-attachments/assets/cb17b264-f6a3-4865-9dec-a898bbbb9759" />

