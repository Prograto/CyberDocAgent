# Cyber Intelligence Agent (Patronus Assignment)

This project builds an **agentic backend system** that converts a static PDF into a **queryable knowledge system**. The system extracts text and tables from the Cyber Ireland 2022 report, stores them in a FAISS vector database, and uses an LLM agent with tools to answer complex questions with **citations and reasoning logs**.

---

# Features

- PDF ETL pipeline (text + table extraction)
- FAISS vector database for document retrieval
- Agent with tools for:
  - Verification queries (with citation + page)
  - Table reasoning queries
  - Mathematical calculations (CAGR)
- FastAPI backend
- Execution trace logs showing agent reasoning

---

# Project Structure

```
cyber-agent/
│
├── etl/
│   extract_text.py
│   extract_tables.py
│   chunk_docs.py
│   build_vector_db.py
│
├── agent/
│   agent.py
│   tools.py
│   retriever.py
│
├── api/
│   main.py
│
├── data/
│   cyber_report.pdf
│
├── logs/
│   query_trace.json
│
├── vectorstore/
│   faiss.index
│   meta.pkl
```

---

# Setup Instructions

## 1. Clone the repository

```
git clone <your-repo-url>
cd cyber-agent
```

---

## 2. Install dependencies

Create a virtual environment (recommended):

```
python -m venv venv
```

Activate it:

Windows
```
venv\Scripts\activate
```

Linux / Mac
```
source venv/bin/activate
```

Install packages:

```
pip install -r requirements.txt
```

---

## 3. Add Groq API Key

Create a `.env` file in the project root.

```
GROQ_API_KEY=your_groq_api_key
```

---

# Build the Knowledge Base

Run the ETL pipeline to extract and index the PDF.

### Go To etl folder

```
cd etl
```

### Step 1: Extract text

```
python extract_text.py
```

### Step 2: Extract tables

```
python extract_tables.py
```

### Step 3: Create document chunks

```
python chunk_docs.py
```

### Step 4: Build FAISS vector database

```
python build_vector_db.py
```

---

# Run the API Server

Start the FastAPI backend:

```
uvicorn api.main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

---

# How to Query the System

Open the interactive API documentation:

```
http://127.0.0.1:8000/docs
```

Then:

1. Find **POST /query**
2. Click **Try it out**
3. Enter a question in the request body
4. Click **Execute**

Example request:

```
{
  "question": "What is the total number of jobs reported?"
}
```

Example response:

```
{
  "answer": "Total Jobs Reported: 7,351 cyber security professionals...",
  "logs": [...]
}
```

---

# Example Test Queries

### Verification

```
What is the total number of jobs reported?
```

```
How many cybersecurity firms were identified in Ireland?
```

### Data Synthesis

```
Compare the concentration of Pure-Play cybersecurity firms in the South-West against the national average.
```

### Forecasting

```
Based on the 2022 baseline and the 2030 job target, what CAGR is required to reach that goal?
```

---

# Execution Logs

The system records the reasoning steps used by the agent.

Logs are saved in:

```
logs/query_trace.json
```

Example trace:

```
[
  {"step":"query_received"},
  {"step":"query_classification"},
  {"step":"retrieval_complete"},
  {"step":"numbers_extracted"},
  {"step":"value_selected"},
  {"step":"answer_generated"}
]
```

These logs demonstrate the **agent's thought process**, tool usage, and reasoning steps used to generate the final answer.

---

# API Endpoint

POST

```
/query
```

Request Body:

```
{
  "question": "Your question here"
}
```

---

# Limitations

- Table extraction may not perfectly capture complex PDF layouts
- The system currently indexes a single document
- Retrieval quality depends on embedding similarity

---

# Future Improvements

- Hybrid search (vector + keyword retrieval)
- Multi-agent orchestration
- Improved table parsing
- Observability tools for agent tracing

---

# Author

Chandra Sekhar Arasavalli
B.Tech Computer Science

