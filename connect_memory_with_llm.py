
import os

from langchain_huggingface import (
    ChatHuggingFace,
    HuggingFaceEmbeddings,
    HuggingFacePipeline
)
from transformers import AutoTokenizer

from langchain_core.prompts import PromptTemplate
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import FAISS

from dotenv import load_dotenv, find_dotenv
load_dotenv(find_dotenv())
# ==========================================
# 1. SETUP HUGGING FACE LLM
# ==========================================

HUGGINGFACE_REPO_ID = "Qwen/Qwen2.5-1.5B-Instruct"


def load_llm(huggingface_repo_id):

    tokenizer = AutoTokenizer.from_pretrained(
        huggingface_repo_id,
        local_files_only=True
    )

    llm = HuggingFacePipeline.from_model_id(
        model_id=huggingface_repo_id,
        task="text-generation",
        model_kwargs={"local_files_only": True},
        pipeline_kwargs={
            "temperature": 0.5,
            "max_new_tokens": 512,
            "do_sample": True,
            "return_full_text": False
        }
    )

    return ChatHuggingFace(
        llm=llm,
        tokenizer=tokenizer,
        model_id=huggingface_repo_id
    )


# ==========================================
# 2. CUSTOM PROMPT TEMPLATE
# ==========================================

CUSTOM_PROMPT_TEMPLATE = """
Use the pieces of information provided in the context
to answer the user's question.

If you don't know the answer, just say that you don't
know. Do not make up an answer.

Do not provide information outside the given context.

Context:
{context}

Question:
{question}

Start the answer directly. No small talk.
"""


def set_custom_prompt(custom_prompt_template):

    prompt = PromptTemplate(
        template=custom_prompt_template,
        input_variables=["context", "question"]
    )

    return prompt


# ==========================================
# 3. LOAD FAISS VECTOR DATABASE
# ==========================================

DB_FAISS_PATH = "vectorestore/db_faiss"

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={"device": "cpu"}
)

if not os.path.exists(
    os.path.join(DB_FAISS_PATH, "index.faiss")
):
    raise FileNotFoundError(
        "FAISS database not found. Create the vector database first."
    )


db = FAISS.load_local(
    DB_FAISS_PATH,
    embedding_model,
    allow_dangerous_deserialization=True
)


# ==========================================
# 4. CREATE RETRIEVAL QA CHAIN
# ==========================================

qa_chain = RetrievalQA.from_chain_type(

    llm=load_llm(HUGGINGFACE_REPO_ID),

    chain_type="stuff",

    retriever=db.as_retriever(
        search_kwargs={"k": 3}
    ),

    return_source_documents=True,

    chain_type_kwargs={
        "prompt": set_custom_prompt(
            CUSTOM_PROMPT_TEMPLATE
        )
    }
)


# ==========================================
# 5. ASK USER QUESTION
# ==========================================

while True:

    user_query = input("\nWrite your question (or type exit): ")

    if user_query.lower() == "exit":
        print("Goodbye!")
        break

    if not user_query.strip():
        print("Please enter a question.")
        continue

    response = qa_chain.invoke(
        {"query": user_query}
    )

    print("\nRESULT:")
    print(response["result"])

    print("\nSOURCE DOCUMENTS:")

    for i, doc in enumerate(
        response["source_documents"], start=1
    ):
        print(f"\nDocument {i}:")
        print(doc.page_content[:500])
        print("Metadata:", doc.metadata)
