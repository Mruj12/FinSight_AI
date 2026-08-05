# ✈️ FinSight AI
### An Intelligent Corporate Travel Expense Analysis System

FinSight AI is an end-to-end Retrieval-Augmented Generation (RAG) application
that lets HR and Finance teams query corporate travel expense data (flights,
hotels, invoices, and company policy) using plain English — instead of
manually digging through spreadsheets and PDFs.

---

## 📖 Project Description

Companies with thousands of traveling employees generate huge volumes of
expense data across CSV exports and scanned invoices. FinSight AI combines:

- **Exact analytics** (pandas) over structured CSV data for precise sums,
  maximums, and per-employee breakdowns — no LLM hallucination risk on numbers.
- **RAG (FAISS + sentence-transformers + Groq Llama 3.1 8B)** over the
  company Travel & Expense Policy PDF for grounded, cited policy answers.
- **OCR (Tesseract)** to extract structured fields from invoice images.
- **Text-to-Speech (gTTS)** so any answer can be listened to.

All wrapped in a multi-page Streamlit application.

---

## 🚀 Features

- 💬 **Expense Chatbot** — ask things like *"Which employee spent the highest
  hotel expense?"*, *"Show all travel expenses for employee ID 5"*, *"Which
  city had the highest travel cost?"*, or *"What counts as a reimbursable
  expense?"*
- 🧮 **Hybrid answer engine** — a lightweight intent router sends numeric /
  aggregate questions to an exact pandas computation, and sends open-ended /
  policy questions through the FAISS + LLM RAG pipeline.
- 🧾 **Invoice OCR** — upload a scanned invoice image; the app OCRs it and
  extracts Hotel Name, Invoice Number, Dates, Charges, Tax/GST, Total Amount,
  Vendor, Address, Phone, and Email (returns `Not Available` when a field is
  missing).
- 🔊 **Text-to-Speech** — convert any chatbot answer into playable audio.
- ⚡ **Performance-aware** — FAISS index and embeddings are built once and
  cached (`st.cache_resource`) and persisted to disk (`outputs/`), with a
  sidebar button to force a rebuild after data changes.
- 🎨 **Professional UI** — sidebar navigation, progress bars, loading
  spinners, success/warning banners, system status indicators.

---

## 🗂️ Project Structure

```
FinSight_AI/
│
├── app.py                  # Streamlit application (entry point)
├── requirements.txt
├── README.md
├── .env.example
│
├── dataset/                # Sample data (flights.csv, hotels.csv, users.csv, Travel_Policy.pdf)
│
├── modules/
│   ├── loader.py            # Phase 2/3: CSV + PDF ingestion & cleaning
│   ├── chunking.py          # Phase 3: text + structured-record chunking, metadata
│   ├── embeddings.py        # Phase 4: sentence-transformers embedding model
│   ├── vector_db.py         # Phase 5: FAISS index build/save/load/search
│   ├── analytics.py         # Exact pandas analytics + question router
│   ├── rag.py                # Phase 6/7: Groq LLM + full RAG pipeline + invoice summarization
│   ├── ocr.py                # Tesseract OCR for invoice images
│   ├── tts.py                 # gTTS text-to-speech
│   └── utils.py               # Shared config, logging, cleaning, validation helpers
│
├── assets/                 # Static assets (logos, icons — optional)
├── outputs/                 # Generated FAISS index, metadata, TTS audio files
├── reports/                 # Space for exported analysis reports
└── docs/
    └── Phase1_Problem_Statement.md
```

---

## 🧠 How the RAG Pipeline Works

```
User Question
     │
     ▼
Analytics Router (pandas) ──► Matched? ──► Exact answer (fast, no LLM)
     │ not matched
     ▼
Query Embedding (sentence-transformers)
     │
     ▼
FAISS Semantic Search (policy chunks + sample expense-record chunks)
     │
     ▼
Context Assembly
     │
     ▼
Groq LLM (Llama 3.1 8B Instruct) + engineered system prompt
     │
     ▼
Grounded Answer + Source Tags
```

This hybrid design exists because semantic vector search is excellent for
*text* (policy clauses, invoice content) but is not reliable for *exact
arithmetic* (sums, maximums) over thousands of structured rows — so those
questions are answered deterministically via pandas instead of the LLM.

---

## 🛠️ Installation

### 1. Prerequisites
- Python 3.10+
- [Tesseract OCR engine](https://github.com/tesseract-ocr/tesseract) installed
  on your system (required for the OCR page):
  - **Windows**: download the installer from the Tesseract GitHub releases page.
  - **macOS**: `brew install tesseract`
  - **Linux (Debian/Ubuntu)**: `sudo apt-get install tesseract-ocr`
- A free [Groq API key](https://console.groq.com/keys)

### 2. Clone / unzip the project
```bash
cd FinSight_AI
```

### 3. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure environment variables
```bash
cp .env.example .env
# then edit .env and paste your GROQ_API_KEY
```

---

## ▶️ Running the App

```bash
streamlit run app.py
```

Then open the URL shown in the terminal (typically `http://localhost:8501`).

On first run, the app will build the FAISS index from the policy PDF and a
sample of expense records — this happens once and is cached/persisted to
`outputs/`. Use the sidebar **"🔄 Rebuild Knowledge Base"** button any time
the underlying dataset files change.

---

## 🖼️ Screenshots

*(Add screenshots of the Home, Chatbot, OCR, and TTS pages here after running
the app locally.)*

- `assets/screenshot_home.png`
- `assets/screenshot_chatbot.png`
- `assets/screenshot_ocr.png`
- `assets/screenshot_tts.png`

---

## 📊 Sample Datasets

The `dataset/` folder includes:
- `flights.csv` — flight booking records (route, price, agency, date, employee code)
- `hotels.csv` — hotel booking records (hotel, city, nights, total, employee code)
- `users.csv` — employee master data (employee code, name, company, gender, age)
- `Travel_Policy.pdf` — the corporate Travel & Expense Reimbursement Policy

---

## 🔭 Future Scope

- Integrate directly with corporate card / ERP APIs for live data ingestion.
- Add role-based authentication (Employee / Manager / Finance Admin views).
- Automated policy-violation flags routed into an approval workflow.
- Support for additional unstructured inputs: meal receipts, taxi receipts,
  and audio expense notes (speech-to-text).
- Swap FAISS for a managed vector DB (e.g. Pinecone/Chroma) for multi-user
  concurrent deployments.
- Add a cross-encoder reranker to improve retrieval precision at scale.

---

## ⚠️ Notes

- This project uses a keyword-based analytics router for common aggregate
  questions to guarantee numeric accuracy; it is not an exhaustive natural
  language understanding system — very unusual phrasings may fall through to
  the LLM, which will do its best with the retrieved context.
- The sample `flights.csv` dataset is large (~270K rows); to keep index
  build times reasonable for a class project, only a capped sample of
  expense records is embedded into FAISS for semantic retrieval/context,
  while **all** records are used for exact analytics computations.