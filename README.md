<div align="center">

<img src="assets/hero.svg" alt="NEXUS RAG - Document Intelligence, Reimagined" width="100%"/>

<br/>

**Upload your documents. Ask in plain English. Get answers grounded in your own files.**

<br/>

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white&labelColor=0b1220)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white&labelColor=0b1220)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-RAG-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white&labelColor=0b1220)](https://www.langchain.com/)
[![FAISS](https://img.shields.io/badge/FAISS-Vector%20Search-0467DF?style=for-the-badge&logo=meta&logoColor=white&labelColor=0b1220)](https://github.com/facebookresearch/faiss)
[![Groq](https://img.shields.io/badge/Groq-Primary%20LLM-F55036?style=for-the-badge&logoColor=white&labelColor=0b1220)](https://groq.com/)
[![Gemini](https://img.shields.io/badge/Gemini-Fallback%20LLM-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white&labelColor=0b1220)](https://ai.google.dev/)
[![HuggingFace](https://img.shields.io/badge/BGE--small-Embeddings-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black&labelColor=0b1220)](https://huggingface.co/BAAI/bge-small-en-v1.5)

[![Stars](https://img.shields.io/github/stars/shubhumre777/nexus-rag?style=for-the-badge&logo=github&color=22d3ee&labelColor=0b1220)](https://github.com/shubhumre777/nexus-rag/stargazers)
[![Forks](https://img.shields.io/github/forks/shubhumre777/nexus-rag?style=for-the-badge&logo=github&color=3b82f6&labelColor=0b1220)](https://github.com/shubhumre777/nexus-rag/network/members)
[![Issues](https://img.shields.io/github/issues/shubhumre777/nexus-rag?style=for-the-badge&color=34d399&labelColor=0b1220)](https://github.com/shubhumre777/nexus-rag/issues)
[![Last commit](https://img.shields.io/github/last-commit/shubhumre777/nexus-rag?style=for-the-badge&color=a78bfa&labelColor=0b1220)](https://github.com/shubhumre777/nexus-rag/commits/main)

<br/>

[**Demo**](#-demo) &nbsp;•&nbsp; [**Features**](#-features) &nbsp;•&nbsp; [**How it works**](#-how-it-works) &nbsp;•&nbsp; [**Hybrid retrieval**](#-hybrid-retrieval) &nbsp;•&nbsp; [**Quick start**](#-quick-start) &nbsp;•&nbsp; [**Deploy**](#-deploy-on-streamlit-community-cloud) &nbsp;•&nbsp; [**Limitations**](#-honest-limitations) &nbsp;•&nbsp; [**Roadmap**](#-roadmap)

</div>

<!--
  LIVE DEMO LINK: add a badge here ONLY after you have opened the deployed app and tested it end to end.
  [![Live demo](https://img.shields.io/badge/Live%20Demo-Open%20App-22d3ee?style=for-the-badge&logo=streamlit&logoColor=white&labelColor=0b1220)](https://YOUR-VERIFIED-APP-URL.streamlit.app)
-->

## 🎬 Product walkthrough

NEXUS RAG follows a simple four-step workflow:

1. **Upload and process** — add PDF, TXT, DOCX or CSV files from the sidebar and start indexing.
2. **Knowledge base ready** — the app confirms that uploaded files have been processed for the current session.
3. **Ask questions** — ask in natural language and receive answers based on retrieved passages.
4. **Check the evidence** — review retrieved source information and verify the answer against the original document. When information is missing, the assistant is instructed to say so rather than invent an answer.

> **Demo corpus note:** The example walkthrough uses eight campus-policy text files covering academic, attendance, examination, hostel, library, placement, scholarship and student-services topics.

## ✨ Features

<table>
<tr>
<td width="33%" valign="top">

### 📄 Multi-format ingestion
Upload **PDF, TXT, DOCX and CSV** files - up to **10 files** per session with a **20 MB** upload limit configured in the app.

</td>
<td width="33%" valign="top">

### 🧬 Semantic embeddings
Chunks are embedded with **BAAI/bge-small-en-v1.5** and indexed in **FAISS** for similarity search by *meaning*.

</td>
<td width="33%" valign="top">

### 🔎 Hybrid retrieval
**BM25** keyword search and **FAISS** vector search are fused with LangChain's **EnsembleRetriever** (0.5 / 0.5).

</td>
</tr>
<tr>
<td width="33%" valign="top">

### 🤖 Dual-LLM generation
**Groq** (`openai/gpt-oss-120b`) answers first; **Gemini** (`gemini-3.6-flash`) is configured as the fallback through LangChain's `with_fallbacks`.

</td>
<td width="33%" valign="top">

### 🛡️ Document-grounded prompt
The prompt tells the model to answer **only from the retrieved context** and to say so when the documents don't contain the answer.

</td>
<td width="33%" valign="top">

### 💬 Chat with history
A Streamlit chat UI keeps the conversation for the active session so you can ask **follow-up questions**.

</td>
</tr>
<tr>
<td width="33%" valign="top">

### 🧾 Retrieved source metadata
The RAG layer returns filenames and available page numbers from retrieved document metadata separately from generated answer text.

</td>
<td width="33%" valign="top">

### 🧹 Session-scoped indexes
Each session builds its own **UUID-named** index; uploads go through temporary storage that is cleaned up after processing.

</td>
<td width="33%" valign="top">

### 🎨 Custom UI
Wide layout, custom CSS theme, project logo and a clear *upload → process → ask* flow.

</td>
</tr>
<tr>
<td width="33%" valign="top">

### ⚡ Progressive answer streaming
The chat UI renders answer text incrementally. If Groq fails before emitting text, Gemini is tried; an interruption after partial output is surfaced for retry rather than silently switching providers.

</td>
<td width="33%" valign="top">

### 🧵 Stream-safe history
Conversation history is updated only after the full response completes successfully. Retrieved filenames and page metadata are displayed separately from generated text.

</td>
<td width="33%" valign="top">

### 🔁 Existing chat compatibility
The non-streaming `chat()` and `ask()` methods remain available for existing callers.

</td>
</tr>
</table>

## 🧠 How it works

NEXUS RAG runs two phases: a one-time **ingestion** phase when you process documents, and a **question-answering** phase for every question you ask.

<br/>

<details open>
<summary><b>🗺️ Interactive architecture diagram (Mermaid)</b></summary>

```mermaid
flowchart LR
    U([👤 User]) --> UI["🖥️ Streamlit UI<br/><code>app.py</code>"]

    subgraph ING["① INGESTION · when you process documents"]
        direction TB
        UP["📤 Upload<br/>PDF · TXT · DOCX · CSV"] --> TMP["🗂️ Temporary files"]
        TMP --> LOAD["📚 Loaders<br/>PyPDF · Text · Docx2txt · CSV"]
        LOAD --> SPLIT["✂️ Chunking<br/>size 1000 · overlap 100"]
        SPLIT --> EMB["🧬 BAAI/bge-small-en-v1.5"]
        EMB --> FAISS[("📦 FAISS index")]
        SPLIT --> BM25[("🔤 BM25 retriever")]
    end

    subgraph QA["② QUESTION ANSWERING · every question"]
        direction TB
        Q["❓ Question + chat history"] --> ENS{{"⚖️ EnsembleRetriever<br/>BM25 0.5 + FAISS 0.5"}}
        ENS --> CTX["📑 Retrieved chunks<br/>+ source filenames"]
        CTX --> PROMPT["📝 Grounded prompt"]
        PROMPT --> GROQ["⚡ Groq<br/>openai/gpt-oss-120b"]
        GROQ -. "on failure" .-> GEM["✨ Gemini<br/>gemini-3.6-flash"]
        GROQ --> ANS["💡 Answer in the UI<br/>fetched from → file"]
        GEM --> ANS
    end

    UI -- "upload + process" --> ING
    UI -- "ask" --> QA
    ING -- "searchable index" --> QA

    classDef cyan fill:#0b2a3a,stroke:#22d3ee,color:#e6f7ff;
    classDef green fill:#0b2f26,stroke:#34d399,color:#eafff6;
    classDef violet fill:#241b4a,stroke:#a78bfa,color:#f1ecff;
    class UP,TMP,LOAD,SPLIT,EMB cyan;
    class Q,CTX,PROMPT,GROQ,GEM,ANS green;
    class FAISS,BM25,ENS violet;
```

> This diagram shows the **code flow**, not a network deployment - everything runs inside one Streamlit process.

</details>

<details>
<summary><b>🔁 Request lifecycle (sequence diagram)</b></summary>

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant UI as Streamlit UI (app.py)
    participant RAG as RAG layer (rag.py)
    participant BM as BM25
    participant FA as FAISS
    participant LLM as Groq → Gemini fallback

    User->>UI: Upload files + click "Process documents"
    UI->>RAG: Load → chunk (1000/100) → embed → index
    RAG-->>UI: index_ready = true

    User->>UI: Ask a question
    UI->>RAG: question + chat history
    par Keyword search
        RAG->>BM: top-k by keyword relevance
    and Semantic search
        RAG->>FA: top-k by vector similarity
    end
    BM-->>RAG: chunks
    FA-->>RAG: chunks
    RAG->>RAG: Ensemble (0.5 / 0.5) → context + filenames
    RAG->>LLM: grounded prompt
    LLM-->>RAG: answer + "fetched from → file"
    RAG-->>UI: answer
    UI-->>User: reply + retrieved sources
```

</details>

## ⚖️ Hybrid retrieval

Keyword search is great at exact terms; vector search is great at *different wording for the same idea*. NEXUS RAG runs both and fuses them.

<br/>

| | 🔤 **BM25** | 🧭 **FAISS** (BGE vectors) |
|---|---|---|
| **Finds** | Passages containing the query's important *words* | Passages with a similar *meaning* |
| **Best for** | Names, IDs, policy terms, exact phrases | Paraphrases and alternative wording |
| **Example** | "minimum attendance requirement" → chunk that literally says *minimum attendance* | "How many classes must a student attend?" → chunk about the *minimum attendance percentage* |
| **Weight** | `0.5` | `0.5` |

> [!TIP]
> The 0.5 / 0.5 weights and the 1000 / 100 chunking are a balanced **starting point**, not a proven optimum. Use `evaluation.py` and `test_dataset.csv` to tune them against your own questions.

## 🧰 Tech stack

| Layer | Technology | Role |
|---|---|---|
| **Language** | Python 3.11 | Application and RAG logic |
| **UI** | Streamlit + custom CSS | Upload workflow, chat interface, session state |
| **Orchestration** | LangChain (`core`, `community`, `classic`, `text-splitters`) | Loaders, splitting, retrievers, prompts, model wiring |
| **Embeddings** | `BAAI/bge-small-en-v1.5` via FastEmbed / ONNX Runtime | Turns chunks and questions into 384-dimensional vectors |
| **Vector index** | FAISS (`faiss-cpu`) | Similarity search over chunk embeddings |
| **Keyword search** | `BM25Retriever` (`rank_bm25`) | Keyword relevance retrieval |
| **Fusion** | `EnsembleRetriever` | Weighted combination of BM25 + FAISS |
| **Primary LLM** | Groq - `openai/gpt-oss-120b` (`langchain-groq`) | Writes the grounded answer |
| **Fallback LLM** | Google Gemini - `gemini-3.6-flash` (`langchain-google-genai`) | Used if the primary call fails |
| **Document parsing** | `pypdf`, `docx2txt`, `TextLoader`, `CSVLoader` | PDF / DOCX / TXT / CSV text extraction |
| **Config** | `python-dotenv`, Streamlit secrets | API keys |

> [!NOTE]
> Model identifiers and provider availability change over time. If initialisation fails, check the currently supported model IDs with Groq and Google.

## 🚀 Quick start

> [!IMPORTANT]
> You need **both** a [Groq API key](https://console.groq.com/keys) and a [Google AI Studio API key](https://aistudio.google.com/apikey). The current `RAG` class checks for both at start-up, even though Gemini is only the fallback.

```bash
# 1 · Clone
git clone https://github.com/shubhumre777/nexus-rag.git
cd nexus-rag

# 2 · Create a virtual environment (Python 3.11)
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3 · Install dependencies
pip install -r requirements.txt
```

**4 · Add your keys** - either as environment variables…

```bash
export GROQ_API_KEY="your-groq-key"
export GOOGLE_API_KEY="your-google-key"
```

…or in a local `.streamlit/secrets.toml` (already in `.gitignore`):

```toml
GROQ_API_KEY   = "your-groq-key"
GOOGLE_API_KEY = "your-google-key"
```

```bash
# 5 · Run
streamlit run app.py
```

Then open the URL Streamlit prints (usually `http://localhost:8501`), upload some documents, click **Process documents**, and start asking.

<details>
<summary><b>🪟 Windows (PowerShell) variant</b></summary>

```powershell
git clone https://github.com/shubhumre777/nexus-rag.git
cd nexus-rag
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:GROQ_API_KEY="your-groq-key"
$env:GOOGLE_API_KEY="your-google-key"
streamlit run app.py
```

</details>

> [!WARNING]
> Never commit real API keys. `.env` and `.streamlit/secrets.toml` are git-ignored, but `.gitignore` cannot remove a secret that was already committed - if one leaks, **revoke and rotate it** with the provider.

## ☁️ Deploy on Streamlit Community Cloud

1. Push the latest code to the `main` branch of your repository.
2. In [Streamlit Community Cloud](https://share.streamlit.io/), create a new app.
3. Select repository `shubhumre777/nexus-rag`, branch `main`, main file `app.py`.
4. Open **Advanced settings → Secrets** and paste (TOML format):

   ```toml
   GROQ_API_KEY   = "paste-your-real-groq-key-here"
   GOOGLE_API_KEY = "paste-your-real-google-key-here"
   ```

5. Deploy, read the logs, and fix any dependency / import / model / secret errors.
6. **Test the whole flow** - upload → process → ask → check sources - before sharing the link.

> [!NOTE]
> Community Cloud filesystems are ephemeral: indexes and uploads can disappear after a restart or rebuild. That's fine for a demo, but not for persistent storage.

## ⚙️ Configuration at a glance

| Setting | Value | Where it matters |
|---|---|---|
| Supported files | `.pdf` `.txt` `.docx` `.csv` | Upload widget |
| Max files / size | 10 files / 20 MB | Upload limits in `app.py` (host limits may also apply) |
| Chunk size | `1000` | Text splitting |
| Chunk overlap | `100` | Keeps context across chunk boundaries |
| Embedding model | `BAAI/bge-small-en-v1.5` via FastEmbed | Vector retrieval |
| Retriever weights | BM25 `0.5` · FAISS `0.5` | `EnsembleRetriever` |
| Primary LLM | Groq `openai/gpt-oss-120b` | Answer generation |
| Fallback LLM | Gemini `gemini-3.6-flash` | Used if the primary call fails |
| Index location | UUID-based per-session path | Keeps concurrent sessions' indexes apart |

### Streaming behavior

The UI uses Streamlit's `st.write_stream()` to render response chunks as they arrive. Groq is the primary streaming provider; Gemini is tried if Groq fails before emitting output. Once partial text has been displayed, the app does not switch providers because that could duplicate or contradict visible text. Instead, it reports the interruption so the user can retry. Retrieved filenames and available page numbers are collected from LangChain Document metadata and shown separately from generated answer text. LangChain chat models whose default `stream()` implementation delegates to `invoke()` remain compatible, but may return a single completed chunk rather than progressive tokens.

**Implementation details:** In `rag.py`, `stream_chat()` retrieves relevant documents, prepares the prompt with the selected conversation's history, and returns a response iterator alongside source metadata. The iterator is produced by `_stream_response_chunks()`, which uses separate LangChain streaming chains for Groq and Gemini with `StrOutputParser`. In `app.py`, the iterator is passed to Streamlit's `st.write_stream()` so answer text can appear progressively in the chat. The completed response is added to conversation history only after the iterator finishes successfully; an interrupted stream is not saved as a completed assistant response.

## 📁 Project structure

```text
nexus-rag/
├── 📄 app.py              # Streamlit app: UI, upload flow, session state, chat
├── 🧠 rag.py              # Core RAG: load → chunk → embed → index → hybrid retrieve → LLM
├── 📦 requirements.txt    # Python dependencies
├── 🧪 evaluation.py       # Evaluation script (separate from live request handling)
├── 🧪 test.py             # Test / experimentation script
├── 📊 test_dataset.csv    # Dataset used with evaluation / testing
├── ▶️  main.py             # Additional entry / script file - confirm its role before relying on it
├── 🙈 .gitignore          # Excludes venvs, .env, Streamlit secrets, FAISS + user indexes, caches
└── 🖼️  assets/
    └── logo.png           # Logo used by the interface
```

## 🔒 Security &amp; privacy

- 🔑 API keys are supplied through **Streamlit secrets** or environment variables - never in source code.
- 🧹 Uploaded files are written to **temporary storage** and cleaned up after processing; the previous index directory is removed when a new one is built.
- 🆔 Each session gets a **UUID-based index path**.
- ☁️ Retrieved passages and your question are **sent to external model providers** (Groq, and Google if the fallback is used). Don't upload confidential or regulated documents unless that is acceptable to you.

> [!CAUTION]
> The code loads FAISS indexes with `allow_dangerous_deserialization=True`. Only load indexes **created by this app** - never a FAISS file from an unknown source.

## 🧭 Honest limitations

NEXUS RAG is a **portfolio / demo project**, not a hardened multi-tenant platform. Being upfront about that:

<details>
<summary><b>Click to expand the full list</b></summary>

- **No authentication or tenant isolation** - UUID index paths separate sessions, but that is not production-grade access control.
- **In-memory chat history** - lost on restart or new session; there is no database.
- **Ephemeral hosting storage** - Community Cloud files and indexes should not be assumed durable.
- **Retrieval quality isn't guaranteed** - 0.5 / 0.5 weights and 1000 / 100 chunking are unvalidated defaults.
- **Source attribution is retrieval-based, not claim-level citation** - the UI displays filenames and available page numbers from retrieved document metadata. This indicates which files supplied context, but does not prove that every generated claim is supported by a specific passage.
- **Scanned PDFs** - image-only PDFs have no extractable text; OCR isn't part of the ingestion path.
- **Scale unknown** - no load tests, latency numbers, or concurrent-user capacity have been measured.
- **Provider dependency** - outages, rate limits, quotas or retired models affect availability, and both API keys are currently required.
- **Unpinned dependencies** - `requirements.txt` has no pinned versions and still contains leftovers (`langchain-ollama`, `ollama`) from earlier local-LLM experiments.
- **Prompting reduces, but can't eliminate, hallucinations.**

</details>

## 🗺️ Roadmap

> These are **planned improvements**, not features that exist today.

**🔧 Reliability &amp; deployment**
- [ ] Verified clean deployment + public URL recorded here
- [ ] Pin tested dependency versions; remove duplicate / unused packages
- [ ] Safe user-facing errors with private diagnostic logging
- [ ] Automated tests for each file type and common parsing failures

**📌 Better sources &amp; grounding**
- [ ] Return source metadata as structured data (filename, page, chunk ID, excerpt)
- [ ] Clickable citations and per-claim references
- [ ] Tests for questions whose answers are *absent* from the documents

**👥 Persistence &amp; users**
- [ ] Authentication and per-user document collections
- [ ] Database-backed conversation history
- [ ] Durable storage / managed vector database
- [ ] User-controlled document deletion and retention

**⚡ Performance &amp; retrieval**
- [ ] Cache the embedding model; run ingestion as a background job
- [ ] Reranking of retrieved passages
- [ ] Tune chunk size and BM25 / FAISS weights from evaluation results
- [ ] OCR for scanned PDFs

**🎛️ Product experience**
- [ ] Ingestion progress bar and per-file status
- [ ] Remove individual documents from the knowledge base
- [ ] Sample-document / demo mode
- [ ] Improved mobile layout and accessibility

## 🧪 RAGAS evaluation

NEXUS RAG includes a **50-question evaluation dataset** in [`test_dataset.csv`](test_dataset.csv), containing **46 answerable** and **4 unanswerable** questions. The expanded evaluation script runs all 50 questions using the application's FAISS + BM25 hybrid retriever.

<div align="center">

<img src="assets/ragas-evaluation-results.svg" alt="NEXUS RAG historical RAGAS baseline scores and 50-question test-set status" width="100%"/>

</div>

### RAGAS results

The scores below are the **historical baseline values recorded in the project resume and first evaluation report**. They are real previously reported measurements, not estimates and **not results from the expanded 50-question run**.

| RAGAS metric | Historical baseline score | Baseline questions evaluated | Coverage in the new 50-question run | What it measures |
|---|---:|---:|---:|---|
| **Faithfulness** | **0.792** | 6 | 50 | Whether generated answer claims are supported by retrieved context |
| **Answer relevancy** | **0.835** | 6 | 50 | Whether the answer addresses the user's question |
| **Context precision** | **1.000** | 3 | 46 answerable | Whether relevant retrieved context is ranked well |
| **Context recall** | **1.000** | 3 | 46 answerable | Whether retrieved context contains the information needed for the reference answer |

> [!IMPORTANT]
> The 0.792 / 0.835 / 1.000 / 1.000 values belong to the earlier small-sample baseline (6 questions for Faithfulness and Answer Relevancy; 3 answerable questions for Context Precision and Recall). They must not be presented as 50-question results. The expanded 50-question run has not yet produced verified scores.

<div align="center">

<img src="assets/ragas-evaluation-coverage.svg" alt="NEXUS RAG 50-question evaluation coverage: 46 answerable and 4 unanswerable" width="100%"/>

</div>

### Evaluation setup

- **Evaluation framework:** RAGAS
- **Expanded dataset:** 50 questions — 46 answerable and 4 unanswerable
- **Retrieval:** FAISS + BM25 `EnsembleRetriever`, matching the application's retriever
- **Retriever weights:** FAISS 0.5 / BM25 0.5
- **Top-K:** 5 from each retriever before ensemble fusion
- **Answer model:** Groq `openai/gpt-oss-120b` (Gemini fallback remains configured in the application)
- **Evaluation judge:** Groq OpenAI-compatible API
- **Answer Relevancy evaluator embeddings:** `BAAI/bge-small-en-v1.5`

Faithfulness and Answer Relevancy are calculated for all 50 questions. Context Precision and Context Recall are calculated only for the 46 answerable questions because those metrics compare retrieved evidence with a reference answer. The four unanswerable questions remain in the set to test whether the RAG system avoids unsupported answers.

### Reproduce the 50-question evaluation

Build the local `faiss_index_bge` index using the same source documents referenced by the dataset. The index must use the current BGE embedding model. Set both `GROQ_API_KEY` and `GOOGLE_API_KEY` in your environment or `.env` file.

```bash
pip install -U ragas pandas openai sentence-transformers python-dotenv
python evaluation.py
```

The script checks that the CSV has exactly 50 rows, evaluates every question, and saves answers, retrieved contexts, sources and metric scores to `evaluation_results.csv` after each question. It prints the average of successfully scored rows at the end.

> The historical scores above are retained for transparency. Replace or supplement them with a new result only after `evaluation.py` completes against the 50-question dataset and matching BGE index.

## ❓ FAQ

<details>
<summary><b>Why use both BM25 and FAISS?</b></summary>
<br/>
BM25 reliably finds exact terms (names, IDs, policy phrases); FAISS finds passages that mean the same thing in different words. Fusing them with <code>EnsembleRetriever</code> gives broader coverage than relying on one method.
</details>

<details>
<summary><b>What's the difference between the embedding model and the LLM?</b></summary>
<br/>
<b>BAAI/bge-small-en-v1.5</b> converts text into vectors for search - it never writes answers. <b>Groq / Gemini</b> read the retrieved context and write the reply.
</details>

<details>
<summary><b>Does it ever answer from general knowledge?</b></summary>
<br/>
The prompt instructs the model to use only the retrieved document context and to say when the information isn't there. That's an instruction, not a guarantee, so verify important answers against the shown source.
</details>

<details>
<summary><b>Why do I need two API keys?</b></summary>
<br/>
The current <code>RAG</code> class checks for both <code>GROQ_API_KEY</code> and <code>GOOGLE_API_KEY</code> on start-up. Making the fallback key optional is a possible future change.
</details>

<details>
<summary><b>Can it read scanned PDFs?</b></summary>
<br/>
Not reliably - image-only PDFs have no extractable text and OCR isn't part of the current ingestion path.
</details>

<details>
<summary><b>Is my data stored permanently?</b></summary>
<br/>
Uploads go through temporary storage and indexes live on the host's local filesystem for the session. Question text and retrieved passages are sent to the configured LLM providers.
</details>

## 🎤 Project summary

> *NEXUS RAG is a document question-answering application built with Python, Streamlit, LangChain, BGE-small embeddings and FAISS. It combines BM25 keyword search with FAISS semantic search through an `EnsembleRetriever`, and uses Groq with a Gemini fallback to generate answers grounded in uploaded PDF, TXT, DOCX and CSV documents.*

```text
UPLOAD → LOAD & EXTRACT → CHUNK (1000/100) → BGE-SMALL EMBEDDINGS → FAISS INDEX
      → BM25 + FAISS HYBRID RETRIEVAL → CONTEXT → GROQ (GEMINI FALLBACK) → GROUNDED ANSWER
```

## 🤝 Contributing

Ideas, bug reports and pull requests are welcome.

1. Fork the repo and create a branch: `git checkout -b feature/amazing-idea`
2. Commit your changes: `git commit -m "Add amazing idea"`
3. Push and open a Pull Request.

Before every push run `git status` and make sure **no API keys, private documents or index folders** are staged.

## 👤 Author

**[@shubhumre777](https://github.com/shubhumre777)**

If NEXUS RAG helped or inspired you, a ⭐ on the repo means a lot!

<br/>

