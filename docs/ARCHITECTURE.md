# Architecture & Engineering Design

## 1. Design Goals

1. **Zero Wasted Computation on Partial Ranges:** When an engineer only needs pages `25–60` of a 300-page specification, `pymupdf4llm` and image extraction run *only* on those resolved page indices.
2. **Deterministic Token Accounting:** Every generated Markdown unit, `INDEX.md`, and `AGENTS.md` is measured with `tiktoken` (`cl100k_base`) and compared against raw PDF text + visual page token overhead.
3. **Real-Time Observability:** Long PDFs with diagram conversion stream stage-by-stage progress (`EXTRACTING`, `FILTERING_IMAGES`, `CONVERTING_DIAGRAMS`, `SPLITTING_INDEXING`, `PACKAGING`) over WebSockets with polling fallback.
4. **Unified Cloud Run Deployment:** A single ASGI server (`FastAPI`) serves both `/api/v1/*` endpoints and the compiled Vite/React SPA (`frontend/dist`), removing cross-origin friction and cutting hosting footprint in half.

---

## 2. Five-Stage Conversion Pipeline

```mermaid
sequenceDiagram
    autonumber
    actor Engineer
    participant UI as React SPA
    participant API as FastAPI Server
    participant Pipe as Async Pipeline
    participant AI as Gemini Multimodal

    Engineer->>UI: Drop PDF file
    UI->>API: POST /api/v1/pdf/inspect
    API-->>UI: pages_count, images_count, toc[], estimated_tokens
    Engineer->>UI: Configure split ranges ("from-to") & options
    UI->>API: POST /api/v1/jobs/upload
    API-->>UI: 200 JobRecord (PENDING)
    UI->>API: WS /api/v1/ws/jobs/{job_id}
    API->>Pipe: BackgroundTask(run_conversion_pipeline)
    Pipe->>Pipe: 1. Resolve page units & repeated header/footer signatures
    Pipe->>Pipe: 2. Global MD5 image deduplication & size filtering
    Pipe->>AI: 3. Concurrent (Semaphore=4) diagram -> Mermaid conversion
    Pipe->>Pipe: 4. Split Markdown + optional compressed PDFs + INDEX.md + AGENTS.md
    Pipe->>Pipe: 5. Package output directory into ZIP
    Pipe-->>UI: WS DONE (100%, metrics, files[])
```

---

## 3. Core Algorithms & Heuristics

### A. Repeated Header & Footer Removal
Many enterprise PDFs stamp project names, classification banners, and `"Page 14 of 120"` on every page.
- For every processed page, the top 3 and bottom 3 non-empty text lines are extracted.
- Numeric tokens are normalized (`\d+ -> <N>`) so dynamic page counters collapse into a single signature.
- Any signature appearing in $\ge \max(3, \lfloor 0.4 \times N_{\text{pages}} \rfloor)$ pages is flagged and stripped from extracted Markdown (excluding headings).

### B. Full-Document Logo Deduplication
Single-pass deduplication keeps the first occurrence of a repeating company logo on page 1. Instead, Doc2Agent hashes every embedded image across all target pages first (`MD5`) and discards *all* occurrences of any image whose hash count exceeds `1` or whose dimensions fall below `min_image_width × min_image_height`.

### C. In-Memory Secret Handling
If an engineer supplies an optional `gemini_api_key` in the UI for diagram conversion, it is passed directly to the background task in memory and **never** written to `JobConfig`, `jobs_db.json`, or logs.

### D. Path-Safe File Operations
All upload filenames are sanitized with `Path(filename).name`, and all file read/update routes enforce `target.resolve().is_relative_to(output_dir.resolve())` to prevent directory traversal.
