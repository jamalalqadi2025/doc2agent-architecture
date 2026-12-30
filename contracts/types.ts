export type SplitMode =
  | 'H2'
  | 'H1'
  | 'CUSTOM_RANGES'
  | 'FIXED_PAGES'
  | 'TOC_BOOKMARKS'
  | 'NONE';

export type ImageMode = 'mermaid_ai' | 'extract_optimized' | 'ignore';

export interface PageRangeItem {
  start_page: number;
  end_page: number;
  title: string;
}

export interface TocEntry {
  level: number;
  title: string;
  start_page: number;
  end_page: number;
}

export interface PdfInspectResponse {
  filename: string;
  pages_count: number;
  images_count: number;
  estimated_raw_tokens: number;
  has_toc: boolean;
  toc: TocEntry[];
}

export interface JobMetrics {
  pages_count: number;
  pages_processed: number;
  diagrams_converted: number;
  images_extracted: number;
  images_discarded: number;
  headers_footers_removed: number;
  split_pdfs_count: number;
  estimated_raw_tokens: number;
  optimized_tokens: number;
  savings_percentage: number;
}

export interface GeneratedFileInfo {
  filename: string;
  file_type: 'markdown' | 'index' | 'agent_guide' | 'pdf' | 'image';
  page_range?: string | null;
  tokens: number;
  size_bytes: number;
}
