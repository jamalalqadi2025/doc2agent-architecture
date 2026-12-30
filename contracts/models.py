from datetime import datetime, timezone
from typing import List, Optional
from pydantic import BaseModel, Field


class PageRangeItem(BaseModel):
    start_page: int = Field(ge=1)
    end_page: int = Field(ge=1)
    title: str = ""


class TocEntry(BaseModel):
    level: int
    title: str
    start_page: int
    end_page: int


class PdfInspectResponse(BaseModel):
    filename: str
    pages_count: int
    images_count: int
    estimated_raw_tokens: int
    has_toc: bool
    toc: List[TocEntry] = Field(default_factory=list)


class JobConfig(BaseModel):
    split_mode: str = Field(
        default="H2",
        pattern="^(H1|H2|CUSTOM_RANGES|FIXED_PAGES|TOC_BOOKMARKS|NONE)$",
    )
    page_ranges: List[PageRangeItem] = Field(default_factory=list)
    pages_per_chunk: int = Field(default=10, ge=1, le=500)
    page_from: Optional[int] = Field(default=None, ge=1)
    page_to: Optional[int] = Field(default=None, ge=1)
    export_split_pdfs: bool = False
    compress_split_pdfs: bool = True
    image_mode: str = Field(
        default="mermaid_ai",
        pattern="^(ignore|extract_optimized|mermaid_ai)$",
    )
    min_image_width: int = Field(default=250, ge=50, le=2000)
    min_image_height: int = Field(default=150, ge=50, le=2000)
    remove_headers_footers: bool = True
    compact_mode: bool = True
    generate_agent_bundle: bool = True


class JobMetrics(BaseModel):
    pages_count: int = 0
    pages_processed: int = 0
    diagrams_converted: int = 0
    images_extracted: int = 0
    images_discarded: int = 0
    headers_footers_removed: int = 0
    split_pdfs_count: int = 0
    estimated_raw_tokens: int = 0
    optimized_tokens: int = 0
    savings_percentage: float = 0.0


class GeneratedFileInfo(BaseModel):
    filename: str
    file_type: str = "markdown"
    page_range: Optional[str] = None
    tokens: int = 0
    size_bytes: int = 0


class JobRecord(BaseModel):
    id: str
    original_filename: str
    status: str = "PENDING"
    stage: str = "QUEUED"
    progress: int = 0
    message: str = ""
    error: Optional[str] = None
    config: JobConfig
    metrics: JobMetrics = Field(default_factory=JobMetrics)
    files: List[GeneratedFileInfo] = Field(default_factory=list)
    created_at: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
