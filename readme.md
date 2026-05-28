# NGOConnect AI 🌍

NGOConnect AI is an AI-powered NGO Information Assistant built using Django, LangChain, Ollama, Llama3, ChromaDB, and Wikipedia Retrieval.

The system allows users to ask questions about NGOs and charitable organizations and receive AI-generated responses using Retrieval-Augmented Generation (RAG).

---

# 🚀 Features

* NGO information retrieval from Wikipedia
* AI-generated responses using Llama3
* Semantic search using embeddings
* ChromaDB vector database integration
* Dynamic NGO detection
* Retrieval-Augmented Generation (RAG)
* Local AI inference using Ollama
* Interactive chatbot interface

---

# 🛠️ Technologies Used

## Frontend

* HTML
* CSS
* JavaScript

## Backend

* Django
* Python

## AI / RAG Stack

* LangChain
* Ollama
* Llama3:8b
* HuggingFace Embeddings
* ChromaDB
* Sentence Transformers

## Data Source

* Wikipedia API

---

# 🧠 How the Project Works

1. User enters NGO-related query
2. NGO name is detected
3. Wikipedia content is retrieved
4. Text is split into chunks
5. Embeddings are generated
6. Chunks are stored in ChromaDB
7. Semantic similarity search retrieves relevant chunks
8. Relevant context is passed to Llama3
9. AI generates final response

---

# 🔄 Project Pipeline

User Query
↓
NGO Detection
↓
Wikipedia Retrieval
↓
Text Chunking
↓
Embeddings Generation
↓
ChromaDB Storage
↓
Semantic Search
↓
Relevant Chunk Retrieval
↓
Llama3 Response Generation

---

# ⚙️ Installation Steps

## 1. Clone Repository

```bash
git clone <repository-link>
cd NGOConnect-AI
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

---

## 4. Install Dependencies

```bash
pip install django
pip install wikipedia-api
pip install langchain
pip install langchain-community
pip install langchain-text-splitters
pip install langchain-huggingface
pip install langchain-chroma
pip install sentence-transformers
pip install chromadb
pip install torch
```

---

## 5. Install Ollama

Download Ollama:

https://ollama.com

---

## 6. Pull Llama3 Model

```bash
ollama pull llama3:8b
```

---

## 7. Run Ollama

```bash
ollama run llama3:8b
```

Keep this terminal running.

---

## 8. Run Django Server

```bash
python manage.py runserver
```

---

# 🌐 Open Application

```text
http://127.0.0.1:8000/
```

---

# 💬 Example Queries

* Tell me about UNICEF
* Who founded Greenpeace?
* Explain WWF
* What does Oxfam do?
* Describe Amnesty International
* Tell me about BRAC NGO
* Explain WaterAid
* Describe CARE International

---

# 📁 Project Structure

```text
NGOConnect-AI/
│
├── home/
├── templates/
├── static/
├── chroma_db/
├── manage.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

# 🔒 Notes

* Project runs completely locally
* No paid APIs are used
* No sensitive credentials are stored
* Embeddings are stored locally using ChromaDB

---

# 👩‍💻 Developed By

Krisha Doshi
