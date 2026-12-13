# 🏥 Medical Chatbot Using RAG and FAISS

## 📌 Overview

The Medical Chatbot is an AI-powered conversational application designed to provide users with relevant medical information through natural language queries.

The project uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from a medical knowledge base and generate context-aware responses using a Large Language Model (LLM).

It integrates FAISS (Facebook AI Similarity Search) for efficient vector similarity search, allowing the chatbot to retrieve relevant medical documents based on user queries.

The primary goal is to make medical information more accessible through an intelligent and interactive chatbot.

## ✨ Features

- 💬 Interactive conversational medical chatbot.
- 🧠 Retrieval-Augmented Generation (RAG) architecture.
- 🔍 FAISS-based vector similarity search.
- 📚 Medical document ingestion and processing.
- 🔗 Context-aware responses using retrieved documents.
- 🤖 LLM-powered natural language generation.
- ⚡ Fast and efficient semantic search.
- 📄 Answers based on the available medical knowledge base.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | RAG pipeline development |
| FAISS | Vector database and similarity search |
| Hugging Face | Embedding models |
| LLM | Natural language response generation |
| Streamlit | User interface |
| PyPDF | PDF document extraction |

## 🏗️ System Architecture

The chatbot follows a Retrieval-Augmented Generation architecture.

### Workflow

1. **Document Loading:** Medical documents and PDF files are loaded into the application.
2. **Text Extraction:** Text is extracted from uploaded documents.
3. **Text Chunking:** Extracted text is divided into smaller chunks for efficient retrieval.
4. **Embedding Generation:** Each text chunk is converted into a numerical vector using an embedding model.
5. **FAISS Indexing:** Generated embeddings are stored in a FAISS vector index.
6. **User Query:** The user submits a medical-related question.
7. **Similarity Search:** FAISS retrieves the most relevant document chunks.
8. **Response Generation:** Retrieved context is passed to the LLM to generate a relevant answer.
9. **Output:** The chatbot displays the generated response to the user.

### RAG Architecture

```text
       Medical Documents (PDF)
                 |
                 v
          Document Loader
                 |
                 v
          Text Extraction
                 |
                 v
           Text Chunking
                 |
                 v
        Embedding Generation
                 |
                 v
          FAISS Vector Store
                 |
                 |
             User Query
                 |
                 v
           Query Embedding
                 |
                 v
        FAISS Similarity Search
                 |
                 v
       Relevant Document Chunks
                 |
                 v
                 LLM
                 |
                 v
       Generated Medical Response
                 |
                 v
             Chatbot UI
