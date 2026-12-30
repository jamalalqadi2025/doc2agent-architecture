# Doc2Agent — AI-Ready System Analysis PDF Splitter & Token Optimizer

> **Portfolio Architecture & System Design Showcase**  
> Transforming long, colorful, image-heavy system analysis PDFs into modular, indexed `Markdown + Mermaid.js` AI Agent context bundles — cutting token consumption by **60% – 85%** while preserving architectural clarity.

🔗 **Live Cloud Run Demo:** https://doc2agent-1071578894790.us-west1.run.app  
🔒 **Full Source Repository:** Private (`jamalalqadi2025/doc2agent`)

---

## 🎯 The Engineering Problem

When software engineers feed long system analysis or architecture PDFs (50–300+ pages full of colors, logos, repeated headers/footers, UI screenshots, and UML/ERD diagrams) directly to AI Coding Agents:
1. **Massive Token Bloat:** Visual page ingestion and decorative PDF clutter burn tens of thousands of tokens per prompt.
2. **Slow Comprehension & Context Loss:** Agents waste context window capacity parsing noisy formatting instead of focusing on the target module.
3. **Lack of Modularity:** Modifying one subsystem forces the agent to re-read the entire specification document.

## 💡 The Solution: Doc2Agent

**Doc2Agent** is a full-stack engineering pipeline (**FastAPI + React/TypeScript + PyMuPDF + tiktoken + Gemini Multimodal**) that inspects, splits, cleans, and repackages heavy PDFs into an **AI-Agent-first bundle**:

- **Instant PDF Inspector:** Pre-scans page count, unique image count, raw token cost, and embedded PDF Bookmarks (`TOC`).
- **4-Way Intelligent Splitting:**
  - **Custom Page Ranges (`from → to`)** with named modules (extracts *only* the requested pages).
  - **Fixed N-Page Chunking** for massive unindexed specifications.
  - **Automatic TOC / Bookmark Splitting** mapped directly to document chapters.
  - **Markdown Heading Splitting (`#` / `##`)** with optional global page-range filtering.
- **Compressed Split PDFs (`split_pdfs/`):** Optionally exports optimized, deflated per-module PDF chunks alongside Markdown.
- **Noise & Header/Footer Stripping:** Digit-normalized edge-line detection strips repeated corporate headers, confidential footers, and page numbers.
- **Smart Image & Diagram Pipeline:**
  - Deduplicates repeated logos across all pages and filters out small icons by dimension.
  - Converts engineering diagrams (`UML`, `ERD`, `Flowcharts`, `Sequence`) into compact **Mermaid.js** blocks (via Gemini API, optional per-request key) or extracts compressed assets.
- **AI Agent Context Protocol (`INDEX.md` + `AGENTS.md`):** Guides AI Agents (Cursor, Antigravity, Claude Code, Copilot) to read the lightweight `INDEX.md` first and load only the exact module needed.

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    UI["React + TypeScript SPA<br/>(RTL UI & Mermaid Preview)"] -->|POST /inspect & /upload| API["FastAPI Backend<br/>(Async Pipeline + WS)"]
    API -->|Realtime Progress| WS["WebSocket Manager"]
    WS --> UI

    API --> S1["1. PDF Inspector & Range Resolver<br/>(PyMuPDF / TOC)"]
    S1 --> S2["2. Header/Footer & Logo Filter<br/>(MD5 Hash + Edge Signatures)"]
    S2 --> S3["3. Text & Table Extractor<br/>(pymupdf4llm + Compact Cleaner)"]
    S3 --> S4["4. Diagram Converter<br/>(Gemini -> Mermaid.js / Assets)"]
    S4 --> S5["5. Module Splitter & Bundler<br/>(INDEX.md + AGENTS.md + ZIP)"]

    S5 --> OUT[("AI-Ready ZIP Bundle")]
```

---

## 📊 Token Optimization Benchmark (Example)

| Metric | Raw System Analysis PDF | Doc2Agent Output Bundle |
|---|---|---|
| **Ingestion Format** | Full visual + text PDF pages | Indexed modular Markdown + Mermaid |
| **Repeated Headers / Logos** | Repeated on every page | Stripped & deduplicated automatically |
| **Diagrams** | Heavy raster images | Clean `mermaid` code blocks |
| **Agent Context Strategy** | Load entire document | Read `INDEX.md` → open 1 target module |
| **Token Reduction** | Baseline (100%) | **60% – 85% token savings** |

---

## 📂 Repository Contents (Public Showcase)

```text
doc2agent-architecture/
├── README.md                    # Project overview, architecture & benchmarks
├── docs/
│   ├── ARCHITECTURE.md          # Detailed pipeline & Cloud Run design
│   └── API_SPEC.md              # REST & WebSocket API contract
├── contracts/
│   ├── models.py                # Pydantic v2 backend domain schemas
│   └── types.ts                 # TypeScript frontend domain interfaces
├── examples/
│   └── sample_output/           # Example AI-ready output (INDEX.md, AGENTS.md, module)
└── docker-compose.example.yml   # Multi-service container topology
```

---

## 🛠️ Tech Stack

- **Backend:** Python 3.13, FastAPI, Uvicorn, Pydantic v2, PyMuPDF (`fitz`), `pymupdf4llm`, `tiktoken`, `google-genai`, WebSockets
- **Frontend:** React 18, TypeScript, Vite, Tailwind CSS, Mermaid.js, Lucide Icons
- **Cloud & DevOps:** Google Cloud Run (unified single-service containerless `--no-build` deploy), Docker & Nginx reverse proxy
