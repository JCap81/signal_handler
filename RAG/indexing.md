# Chunking & Indexing Notes

Just some working notes for my current RAG setup: indexing text-only PDFs in English using `nomic-embed-text-v1.5` and Qdrant.

## What I'm Actually Doing Right Now
- **Indexing only** for now (not wiring up retrieval or an LLM yet)
- **Text-only PDFs** (no OCR needed)
- **English** documents only

## The Pipeline

![Indexing Pipeline](./architecture.png)

`ingest .pdf -> pypdf -> chunk file -> embed -> store -> retrieve ready`

- **pypdf** (under the LangChain umbrella) pulls the raw text out of the PDF
- **chunk file** splits that text into retrieval-sized pieces
- **embed** runs each chunk through the embedding model
- **store** drops the vectors and metadata into Qdrant
- **retrieve ready** just means indexing is done

## Embedding Model
I'm using `nomic-embed-text-v1.5` locally through LM Studio (OpenAI-compatible endpoint).

- **Dimensions:** 768 (each chunk becomes a list of 768 floats)
- **Max context:** 8192 tokens — that's just the input ceiling, not a target chunk size

### Quick note on dimensions
A lot of people imagine dimensions as labeled traits like "color" or "size". They aren't. They're just opaque semantic axes the model learned during training. A single number doesn't mean anything on its own — the meaning comes from the whole pattern across all 768 numbers. Two chunks about similar things end up close together in that 768-dimensional space.

The main practical catch: your Qdrant collection has to be created with `size=768`. If it doesn't match, the upsert will fail.

### Prefixes (don't forget these)
Nomic was trained with task prefixes, so use them:
- Indexing docs: `search_document: <text>`
- Querying later: `search_query: <text>`

If whatever wrapper you're using (like LangChain pointed at LM Studio) doesn't add them automatically, prepend them yourself. Missing or mixed prefixes noticeably hurts retrieval.

## Chunking
Your chunk size is basically your search granularity. Since retrieval returns top-K chunks, smaller chunks give you sharper, more precise hits, while bigger chunks bring more surrounding context but blur the meaning inside the embedding.

What I'm starting with:
- **256–512 tokens** per chunk (roughly 300–700 English characters)
- **10–20% overlap** so sentences split across boundaries don't get lost
- **Structure-aware splitting** (paragraphs, headings, sentences) instead of dumb fixed-size cuts when possible

Why not just use the full 8192 context? Three reasons:
1. Huge chunks average out the semantics and make precise retrieval worse.
2. Character-count heuristics tend to undercount real BPE tokens, so "1500 tokens" might actually blow past your limit.
3. Some wrappers default to 2048 context anyway, so larger chunks will error out unless overridden.

### Cleaning up pypdf output
pypdf text is usually messy, so it's worth a quick cleanup before splitting:
- Join hyphenated line breaks (`exam-\nple` -> `example`)
- Collapse extra whitespace and repeated newlines
- Strip out repeated headers/footers if they're consistent

## Vector DB (Qdrant)
Right now I'm running Qdrant in **embedded mode**:

`QdrantClient(path="./qdrant_data")`

It's basically SQLite for vectors — it just writes files to a local folder. No server, no port 6333, no telnet, no daemon. The catch is it takes an exclusive file lock, so only one script can touch it at a time. Data sticks around between runs though.

- Create collection with `vectors_config={"size": 768, "distance": "Cosine"}`
- Store useful metadata in the payload: source filename, page number, chunk index

## Retrieval Top-K (for later)
Just noting this while it's fresh: retrieval top-K is how many nearest chunks the DB hands back (I'll start around 3–5). It's a deterministic ranked list by similarity — completely different from an LLM's sampling top-K, which is just generation randomness.