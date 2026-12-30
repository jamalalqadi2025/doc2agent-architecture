# API Specification (`v2.0`)

Base Path: `/api/v1`

## Endpoints Overview

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/health` | Health check (`{"status": "ok", "version": "2.0.0"}`) |
| `POST` | `/api/v1/pdf/inspect` | Inspect PDF page count, images, token estimate, and embedded TOC |
| `POST` | `/api/v1/jobs/upload` | Create conversion job with split mode, page ranges, and optimizers |
| `GET` | `/api/v1/jobs` | List conversion jobs sorted by newest |
| `GET` | `/api/v1/jobs/{job_id}` | Get job status, metrics, and generated file metadata |
| `GET` | `/api/v1/jobs/{job_id}/files/{filename}` | Read Markdown content or download split PDF / extracted image |
| `PUT` | `/api/v1/jobs/{job_id}/files/{filename}` | Update Markdown module, recalculate tokens & rebuild ZIP |
| `GET` | `/api/v1/jobs/{job_id}/download` | Download final AI-ready `.zip` bundle |
| `DELETE` | `/api/v1/jobs/{job_id}` | Delete job and clean up workspace files |
| `WS` | `/api/v1/ws/jobs/{job_id}` | Real-time job progress and metrics stream |

---

## Key Payloads

### `POST /api/v1/pdf/inspect` Response
```json
{
  "filename": "enterprise_erp_srs.pdf",
  "pages_count": 124,
  "images_count": 38,
  "estimated_raw_tokens": 182400,
  "has_toc": true,
  "toc": [
    { "level": 1, "title": "1. System Overview", "start_page": 1, "end_page": 14 },
    { "level": 1, "title": "2. Database & ERD", "start_page": 15, "end_page": 42 }
  ]
}
```

### `POST /api/v1/jobs/upload` Form Parameters
- `file`: PDF binary (`max 100 MB`)
- `split_mode`: `CUSTOM_RANGES | FIXED_PAGES | TOC_BOOKMARKS | H2 | H1 | NONE`
- `page_ranges_json`: JSON array of `{"start_page": int, "end_page": int, "title": string}`
- `pages_per_chunk`: integer (used when `split_mode=FIXED_PAGES`)
- `page_from`, `page_to`: optional global page range filter
- `export_split_pdfs`: boolean (`true` exports `split_pdfs/*.pdf`)
- `compress_split_pdfs`: boolean
- `image_mode`: `mermaid_ai | extract_optimized | ignore`
- `remove_headers_footers`: boolean
- `compact_mode`: boolean
- `generate_agent_bundle`: boolean (`INDEX.md` + `AGENTS.md`)
- `gemini_api_key`: optional ephemeral string (never persisted)
