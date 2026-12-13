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

## 📂 Project Structure

    Medical-Chatbot/
    │
    ├── data/
    │   └── medical_documents/
    │
    ├── faiss_index/
    │   └── vector_store/
    │
    ├── src/
    │   ├── document_loader.py
    │   ├── text_splitter.py
    │   ├── embeddings.py
    │   ├── vector_store.py
    │   └── chatbot.py
    │
    ├── app.py
    ├── requirements.txt
    ├── .env
    ├── .gitignore
    └── README.md

## ⚙️ Installation and Setup

### 1. Clone the Repository

    git clone https://github.com/your-username/Medical-Chatbot.git

### 2. Navigate to the Project Directory

    cd Medical-Chatbot

### 3. Create a Virtual Environment

    python -m venv venv

### Activate the Environment

**Windows:**

    venv\Scripts\activate

**Linux / macOS:**

    source venv/bin/activate

### 4. Install Dependencies

    pip install -r requirements.txt

### 5. Configure Environment Variables

Create a `.env` file in the root directory.

    LLM_API_KEY=your_api_key_here

Add the environment variables required by your selected LLM provider.

**Note:** Never upload your actual API keys or `.env` secrets to GitHub.

### 6. Run the Application

    streamlit run app.py

The application will open in your browser.

## 🔍 How It Works

The chatbot uses semantic search to identify relevant information from the medical knowledge base.

### Example

**User Query:**

"What are the common symptoms of diabetes?"

### Retrieval Process

1. The question is converted into an embedding.
2. FAISS searches the vector database.
3. Relevant medical document chunks are retrieved.
4. The retrieved information is provided as context to the LLM.

### Generated Response

The chatbot generates an answer based on the retrieved medical information.

## 🚀 Future Enhancements

- Integration with additional medical knowledge sources.
- Support for multiple languages.
- Voice-based interaction.
- Conversation history and memory.
- Improved medical document retrieval.
- Source citations for generated answers.
- Integration with verified medical databases.
- Improved hallucination detection and response validation.

## 🔐 Safety and Disclaimer

This chatbot is developed for educational and informational purposes only.

- It is not a replacement for professional medical advice, diagnosis, or treatment.
- Generated responses may contain inaccuracies.
- Users should consult qualified healthcare professionals for medical concerns.
- The chatbot should not be used for medical emergencies.
- Medical documents used as the knowledge base should come from reliable and verified sources.

## 👨‍💻 Contribution

Contributions are welcome!

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push the branch.
5. Submit a Pull Request.

## 📜 License

This project is intended for educational purposes. Add an appropriate open-source license if you plan to distribute it.

---

**Developed with ❤️ using Python, RAG, FAISS, and Large Language Models.**
