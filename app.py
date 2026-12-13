import os
import uuid
from pathlib import Path

import streamlit as st
from dotenv import find_dotenv, load_dotenv

from langchain_core.prompts import PromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_huggingface import ChatHuggingFace, HuggingFaceEmbeddings, HuggingFacePipeline
from transformers import AutoTokenizer

load_dotenv(find_dotenv())

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Medical Q&A assistant",
    page_icon="🩺",
    layout="centered",
    initial_sidebar_state="expanded",
)

HUGGINGFACE_REPO_ID = "Qwen/Qwen2.5-1.5B-Instruct"
EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
DB_FAISS_PATH = "vectorestore/db_faiss"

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
""".strip()


# ==========================================
# CACHED RESOURCES (loaded once per server)
# ==========================================


@st.cache_resource(show_spinner="Loading embedding model...")
def load_embedding_model():
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL_NAME,
        model_kwargs={"device": "cpu"},
    )


@st.cache_resource(
    show_spinner="Loading FAISS vector database...",
)
def load_vectorstore():
    if not os.path.exists(os.path.join(DB_FAISS_PATH, "index.faiss")):
        raise FileNotFoundError(
            "FAISS database not found. Run create_memory_for_llm.py first."
        )
    return FAISS.load_local(
        DB_FAISS_PATH,
        load_embedding_model(),
        allow_dangerous_deserialization=True,
    )


@st.cache_resource(show_spinner="Loading the language model (this may take a while)...")
def load_llm():
    tokenizer = AutoTokenizer.from_pretrained(
        HUGGINGFACE_REPO_ID,
        local_files_only=True,
    )
    pipeline = HuggingFacePipeline.from_model_id(
        model_id=HUGGINGFACE_REPO_ID,
        task="text-generation",
        model_kwargs={"local_files_only": True},
        pipeline_kwargs={
            "temperature": 0.5,
            "max_new_tokens": 512,
            "do_sample": True,
            "return_full_text": False,
        },
    )
    chat_llm = ChatHuggingFace(
        llm=pipeline,
        tokenizer=tokenizer,
        model_id=HUGGINGFACE_REPO_ID,
    )
    return chat_llm


def retrieve(query, k):
    db = load_vectorstore()
    return db.as_retriever(search_kwargs={"k": k}).invoke(query)


def stream_answer(question, docs):
    llm = load_llm()
    context = "\n\n".join(doc.page_content for doc in docs)
    prompt = CUSTOM_PROMPT_TEMPLATE.format(context=context, question=question)
    for chunk in llm.stream(prompt):
        content = getattr(chunk, "content", "")
        if isinstance(content, list):
            content = "".join(
                part.get("text", "") for part in content if isinstance(part, dict)
            )
        if content:
            yield content


# ==========================================
# SESSION STATE
# ==========================================

st.session_state.setdefault("messages", [])


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:
    st.header("About")
    st.caption(
        "An assistant that answers medical questions using passages "
        "retrieved from the Gale Encyclopedia of Medicine with a "
        "locally running language model."
    )
    st.caption(
        f"Model: {HUGGINGFACE_REPO_ID}  \n"
        f"Embeddings: {EMBEDDING_MODEL_NAME}  \n"
        "Index: FAISS"
    )
    st.divider()
    k = st.slider(
        "Encyclopedia passages to retrieve",
        min_value=1,
        max_value=8,
        value=3,
        key="k",
    )
    st.divider()
    if st.button("Clear conversation", icon=":material/refresh:", width="stretch"):
        st.session_state.messages = []
        st.rerun()
    st.divider()
    st.caption("⚠ This is general information, not medical advice.")


# ==========================================
# MAIN CHAT AREA
# ==========================================

st.title("Medical Q&A")
st.caption("Informational answers from the Gale Encyclopedia of Medicine.")


def render_sources(sources):
    with st.status(f"Sources ({len(sources)})", type="compact", state="complete"):
        for i, source in enumerate(sources, start=1):
            page = source["page"]
            page_label = f"page {page}" if page is not None else "page unknown"
            st.caption(f"Passage {i} — {source['file']}, {page_label}")
            st.markdown(source["snippet"])


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["role"] == "assistant" and msg.get("sources"):
            render_sources(msg["sources"])
        st.markdown(msg["content"])


SUGGESTIONS = {
    "What is diabetes?": "What is diabetes?",
    "What are the symptoms of asthma?": "What are the symptoms of asthma?",
    "How does the immune system work?": "How does the immune system work?",
    "What causes headaches?": "What causes headaches?",
}

suggestions_slot = st.empty()
prompt = st.chat_input("Ask a medical question", submit_mode="disable")

if not st.session_state.messages:
    selected = suggestions_slot.pills(
        "Try asking:",
        list(SUGGESTIONS.keys()),
        label_visibility="collapsed",
    )
    if selected:
        prompt = SUGGESTIONS[selected]
        suggestions_slot.empty()

if prompt and prompt.strip():
    st.session_state.messages.append(
        {"id": uuid.uuid4().hex, "role": "user", "content": prompt}
    )
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🩺"):
        with st.status("Searching the encyclopedia", type="step") as status:
            docs = retrieve(prompt, k=st.session_state.k)
            status.update(
                label=f"Found {len(docs)} passages", state="complete",
            )
            sources = []
            for i, doc in enumerate(docs, start=1):
                metadata = doc.metadata or {}
                page = metadata.get("page")
                file_name = Path(str(metadata.get("source", ""))).name or "Encyclopedia"
                snippet = doc.page_content[:400]
                sources.append(
                    {"snippet": snippet, "page": page, "file": file_name}
                )
                st.caption(
                    f"Passage {i} — {file_name}, "
                    f"{f'page {page}' if page is not None else 'page unknown'}"
                )
                st.markdown(snippet)

        if docs:
            answer = st.write_stream(stream_answer(prompt, docs))
            st.session_state.messages.append(
                {
                    "id": uuid.uuid4().hex,
                    "role": "assistant",
                    "content": answer,
                    "sources": sources,
                }
            )
        else:
            answer = "I couldn't find anything about that in the encyclopedia."
            st.markdown(answer)
            st.session_state.messages.append(
                {"id": uuid.uuid4().hex, "role": "assistant", "content": answer}
            )
