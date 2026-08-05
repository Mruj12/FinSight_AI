import streamlit as st

import os
if "GROQ_API_KEY" in st.secrets:
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]

from modules.loader import load_csv, load_pdf
from modules.chunking import split_text
# from modules.embeddings import create_embeddings, model
from modules.embeddings import create_embeddings, model
import numpy as np
from modules.vector_db import create_vector_db, search
from modules.rag import ask_llama
from modules.ocr import extract_text
from modules.tts import text_to_speech


@st.cache_resource
def build_vector_db(chunks):
    embeddings = create_embeddings(chunks)
    index = create_vector_db(embeddings)
    return index, embeddings

@st.cache_data
def create_chunks(text):
    return split_text(text)


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="FinSight AI",
    page_icon="💰",
    layout="wide"
)

st.title("💰 FinSight AI")
st.subheader("An Intelligent Corporate Travel Expense Analysis System")

# ============================================================
# SESSION STATE
# ============================================================

if "chunks" not in st.session_state:
    st.session_state.chunks = None

if "index" not in st.session_state:
    st.session_state.index = None

if "embeddings" not in st.session_state:
    st.session_state.embeddings = None

if "processed" not in st.session_state:
    st.session_state.processed = False

# ============================================================
# SIDEBAR
# ============================================================

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "💬 Expense Chatbot",
        "📸 OCR",
        "🔊 Text-to-Speech"
    ]
)

# ============================================================
# HOME
# ============================================================

if page == "🏠 Home":

    st.markdown("""
## Welcome to FinSight AI

FinSight AI is an Intelligent Corporate Travel Expense Analysis System.

### Features

- 📄 Upload Travel PDFs
- 📊 Upload CSV Expense Files
- 🤖 AI Expense Chatbot (Llama 3.1)
- 🔍 RAG using FAISS
- 📸 OCR Invoice Extraction
- 🔊 Text to Speech

---
""")

# ============================================================
# CHATBOT
# ============================================================

elif page == "💬 Expense Chatbot":

    st.header("💬 Corporate Expense Chatbot")

    uploaded_files = st.file_uploader(
        "Upload CSV or PDF files",
        type=["csv", "pdf"],
        accept_multiple_files=True
    )

    # ---------------- PROCESS BUTTON ----------------

    if uploaded_files:

        if st.button("📥 Process Files"):

            all_text = ""

            with st.spinner("Reading files..."):

                for file in uploaded_files:

                    if file.name.endswith(".csv"):

                        df = load_csv(file)

                        # Limit records for faster processing
                        df = df.head(1000)

                        all_text += "\n".join(
                            df.astype(str)
                            .apply(lambda x: " | ".join(x), axis=1)
                        )

                        all_text += "\n\n"
 
                            
                    elif file.name.endswith(".pdf"):

                        pdf = load_pdf(file)

                        all_text += pdf
                        all_text += "\n"
            with st.spinner("Creating chunks..."):
                chunks = create_chunks(all_text)

            with st.spinner(f"Generating embeddings for {len(chunks)} chunks..."):
                index, embeddings = build_vector_db(chunks)

                st.session_state.chunks = chunks
                st.session_state.index = index
                st.session_state.embeddings = embeddings
                st.session_state.processed = True
            st.success("✅ Files processed successfully!")

            st.info(f"Created {len(chunks)} chunks.")

    # ---------------- CHAT ----------------

    if st.session_state.processed:

        st.divider()

        st.subheader("Ask Questions")

        question = st.text_input(
            "Enter your question",
            placeholder="Example: Which employee spent the most on hotels?"
        )

        if st.button("Ask AI"):

            if question:

                with st.spinner("Searching..."):

                    query_embedding = np.array( 
                     model.encode([question]),
                        dtype="float32"
                        )

                    results = search(
                        st.session_state.index,
                        st.session_state.chunks,
                        st.session_state.embeddings,
                        query_embedding
                        )
                    context = ""

                    for text in results:
                        context += text
                        context += "\n\n"

                with st.spinner("Generating Answer..."):

                    answer = ask_llama(
                        context,
                        question
                    )

                st.subheader("Answer")

                st.success(answer)

                audio = text_to_speech(answer)

                st.audio(audio)

            else:

                st.warning("Please enter a question.")

# ============================================================
# OCR
# ============================================================

elif page == "📸 OCR":

    st.header("📸 OCR Receipt Reader")

    image = st.file_uploader(
        "Upload Receipt",
        type=["jpg", "jpeg", "png"]
    )

    if image:

        st.image(
            image,
            use_container_width=True
            )
        with st.spinner("Extracting text..."):

            text = extract_text(image)

        st.subheader("OCR Text")

        st.text_area(
            "",
            text,
            height=250
        )

        if st.button("Generate AI Summary"):

            summary = ask_llama(
                text,
                """
Summarize this invoice.

Extract:

Hotel Name

Invoice Number

Invoice Date

Due Date

Customer Name

Room Charges

Food Charges

Drinks Charges

Tax

Total Amount

If any field is missing write Not Available.
"""
            )

            st.subheader("Invoice Summary")

            st.success(summary)

# ============================================================
# TTS
# ============================================================

elif page == "🔊 Text-to-Speech":

    st.header("🔊 Text to Speech")

    text = st.text_area(
        "Enter text"
    )

    if st.button("Convert"):

        if text:

            audio = text_to_speech(text)

            st.audio(audio)

        else:

            st.warning("Please enter text.")