# from langchain.chains import RetrievalQA

# from langchain_huggingface import (
#     HuggingFaceEndpoint,
#     HuggingFaceEmbeddings
# )

# from langchain_core.prompts import PromptTemplate

# from langchain_community.vectorstores import FAISS

# print("All LangChain imports successful!")

# from huggingface_hub import model_info

# model_id = "sentence-transformers/all-MiniLM-L6-v2"

# try:
#     info = model_info(model_id)
#     print("Model found:", info.id)
# except Exception as e:
#     print("Hugging Face error:", e)


import os
from huggingface_hub import InferenceClient

token = os.getenv("HF_TOKEN")

if not token:
    raise ValueError("HF_TOKEN not found")

client = InferenceClient(
    provider="auto",
    api_key=token
)

response = client.chat.completions.create(
    model="Qwen/Qwen2.5-7B-Instruct",
    messages=[
        {
            "role": "user",
            "content": "Explain artificial intelligence briefly."
        }
    ],
    max_tokens=100
)

print(response.choices[0].message.content)

