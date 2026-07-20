"""
=============================================================
  FRAUD INTELLIGENCE RAG — Pinecone Ingestion Script
  Embeddings: Google gemini-embedding-001 (FREE, 3072 dims)
=============================================================
  Parses the knowledge base markdown, generates Google
  Gemini embeddings, and upserts all chunks to Pinecone.

  Usage:
      python ingest_to_pinecone.py

  Requirements:
      - .env file with GOOGLE_API_KEY and PINECONE_API_KEY
      - fraud_intelligence_rag_knowledge_base.md in same folder
=============================================================
"""

import os
import re
import time
import requests
from pathlib import Path
from dotenv import load_dotenv
from tqdm import tqdm
from pinecone import Pinecone, ServerlessSpec

# ─────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────
load_dotenv()

GOOGLE_API_KEY   = os.getenv("GOOGLE_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME       = os.getenv("PINECONE_INDEX_NAME", "fraud-intelligence")
CLOUD            = os.getenv("PINECONE_CLOUD", "aws")
REGION           = os.getenv("PINECONE_REGION", "us-east-1")

EMBEDDING_MODEL  = "gemini-embedding-001"
EMBEDDING_DIMS   = 3072
GOOGLE_EMBED_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-001:embedContent"
BATCH_SIZE       = 50
KB_FILE          = Path(__file__).parent / "fraud_intelligence_rag_knowledge_base.md"


# ─────────────────────────────────────────────
# STEP 1: PARSE MARKDOWN INTO CHUNKS
# ─────────────────────────────────────────────

def extract_inline(text: str, field: str) -> str:
    """
    Extract an inline field value.
    Handles both:  **Field Name:** value
    and:           **Field Name:** value  (with trailing spaces/markdown)
    """
    pattern = rf"\*\*{re.escape(field)}:\*\*\s*(.+)"
    match = re.search(pattern, text)
    if not match:
        return ""
    val = match.group(1).strip()
    # Remove trailing markdown artifacts like '  ' or extra spaces
    val = re.sub(r'\s{2,}$', '', val).strip()
    return val


def extract_list(text: str, field: str) -> list:
    """
    Extract a bullet list or numbered list under a field header.
    Handles:
        **Field:**
        - item1
        - item2
    and:
        **Field:**
        1. item1
        2. item2
    """
    # Find the field header and grab all lines below it that are list items
    pattern = rf"\*\*{re.escape(field)}[^*]*:\*\*\s*\n((?:\s*(?:[-•]|\d+\.)\s*.+\n?)+)"
    match = re.search(pattern, text)
    if not match:
        return []
    raw = match.group(1)
    items = re.findall(r'(?:[-•]|\d+\.)\s*(.+)', raw)
    return [i.strip() for i in items if i.strip()]


def extract_inline_list(text: str, field: str) -> list:
    """
    Extract a comma-separated inline field into a list.
    e.g.: **Keywords:** QR code fraud, QR tampering, UPI QR
    """
    val = extract_inline(text, field)
    if not val:
        return []
    return [x.strip() for x in val.split(',') if x.strip()]


def extract_block(text: str, field: str) -> str:
    """
    Extract a multi-line text block under a field header (like Detailed Context).
    Stops at the next **Field:** header or end of string.
    """
    pattern = rf"\*\*{re.escape(field)}:\*\*\s*\n([\s\S]+?)(?=\n\*\*[A-Za-z]|\Z)"
    match = re.search(pattern, text, re.IGNORECASE)
    if not match:
        return ""
    return match.group(1).strip()


def parse_knowledge_base(filepath: Path) -> list:
    """
    Parse the markdown KB into a list of chunk dicts.
    Chunks are delimited by '### KO-' headers.
    """
    content = filepath.read_text(encoding="utf-8")

    # Split on ### KO- headers (lookahead keeps the header in each chunk)
    chunk_pattern = re.compile(r"(?=^### KO-)", re.MULTILINE)
    raw_chunks = chunk_pattern.split(content)

    # Keep only chunks that actually start with a KO- header
    raw_chunks = [c.strip() for c in raw_chunks if c.strip().startswith("### KO-")]

    print(f"   Raw chunks detected: {len(raw_chunks)}")

    chunks = []
    for raw in raw_chunks:
        # Extract chunk ID from the header line (### KO-SOMETHING)
        header_match = re.match(r"### (KO-\S+)", raw)
        chunk_id = header_match.group(1) if header_match else f"chunk_{len(chunks)}"

        # ── Extract all fields using Title Case field names ──────
        title              = extract_inline(raw, "Title")
        parent_topic       = extract_inline(raw, "Parent Topic")
        subtopic           = extract_inline(raw, "Subtopic")
        source_authority   = extract_inline(raw, "Source Authority")
        authority_level    = extract_inline(raw, "Authority Level")
        trust_score        = extract_inline(raw, "Trust Score")
        embedding_priority = extract_inline(raw, "Embedding Priority")
        publication_date   = extract_inline(raw, "Publication Date")
        victim_profile     = extract_inline(raw, "Victim Profile")
        scam_type          = extract_inline(raw, "Scam Type")
        fraud_category     = extract_inline(raw, "Fraud Category")
        attack_vector      = extract_inline(raw, "Attack Vector")
        summary            = extract_inline(raw, "Summary")

        # Inline comma-separated fields
        keywords    = extract_inline_list(raw, "Keywords")
        tags        = extract_inline_list(raw, "Tags")
        source_docs = extract_inline_list(raw, "Source Documents")

        # List fields
        psych_triggers   = extract_list(raw, "Psychological Triggers")
        red_flags        = extract_list(raw, "Red Flags")
        prevention_steps = extract_list(raw, "Prevention Steps")
        recovery_steps   = extract_list(raw, "Recovery Steps")
        tech_indicators  = extract_list(raw, "Technology Used")
        questions        = extract_list(raw, "Questions This Chunk Answers")
        detection_signals = extract_list(raw, "Detection Signals")

        # Multi-line detailed context block
        detailed_context = extract_block(raw, "Detailed Context")
        if not detailed_context:
            detailed_context = summary  # fallback to summary

        # ── Build text to embed ──────────────────────────────────
        embed_parts = []
        if title:             embed_parts.append(f"Title: {title}")
        if parent_topic:      embed_parts.append(f"Topic: {parent_topic}")
        if subtopic:          embed_parts.append(f"Subtopic: {subtopic}")
        if scam_type:         embed_parts.append(f"Scam Type: {scam_type}")
        if detailed_context:  embed_parts.append(f"Context:\n{detailed_context}")
        if keywords:          embed_parts.append(f"Keywords: {', '.join(keywords)}")
        if questions:         embed_parts.append("Questions answered:\n" + "\n".join(f"- {q}" for q in questions))
        if red_flags:         embed_parts.append(f"Red flags: {', '.join(red_flags[:5])}")
        if prevention_steps:  embed_parts.append(f"Prevention: {', '.join(prevention_steps[:5])}")

        embed_text = "\n\n".join(embed_parts)

        # ── Pinecone metadata ────────────────────────────────────
        metadata = {
            "chunk_id":               chunk_id,
            "title":                  title,
            "parent_topic":           parent_topic,
            "subtopic":               subtopic,
            "source_authority":       source_authority,
            "authority_level":        authority_level,
            "trust_score":            trust_score,
            "language":               "en",
            "embedding_priority":     embedding_priority,
            "publication_date":       publication_date,
            "scam_type":              scam_type,
            "fraud_category":         fraud_category,
            "attack_vector":          attack_vector,
            "victim_profile":         victim_profile,
            "keywords":               keywords[:20],
            "tags":                   tags[:20],
            "red_flags":              red_flags[:10],
            "prevention_steps":       prevention_steps[:10],
            "recovery_steps":         recovery_steps[:10],
            "psychological_triggers": psych_triggers[:10],
            "technical_indicators":   tech_indicators[:10],
            "detection_signals":      detection_signals[:10],
            "questions":              questions[:10],
            "source_documents":       source_docs[:5],
            "text_preview":           embed_text[:500],
        }

        chunks.append({
            "id":         chunk_id,
            "embed_text": embed_text,
            "metadata":   metadata,
        })

    return chunks


# ─────────────────────────────────────────────
# STEP 2: GENERATE EMBEDDINGS (Google Gemini)
# ─────────────────────────────────────────────

def get_embedding(api_key: str, text: str) -> list:
    """
    Generate embedding by calling Google's v1 REST API directly.
    Bypasses the SDK to avoid v1beta routing issues.
    """
    # Truncate to 8000 chars to stay within token limits
    text = text[:8000]

    response = requests.post(
        GOOGLE_EMBED_URL,
        params={"key": api_key},
        headers={"Content-Type": "application/json"},
        json={
            "model": f"models/{EMBEDDING_MODEL}",
            "content": {"parts": [{"text": text}]},
            "taskType": "RETRIEVAL_DOCUMENT"
        }
    )

    if response.status_code != 200:
        raise Exception(f"Google Embedding API error {response.status_code}: {response.text}")

    return response.json()["embedding"]["values"]


# ─────────────────────────────────────────────
# STEP 3: UPSERT TO PINECONE
# ─────────────────────────────────────────────

def upsert_to_pinecone(chunks: list, embeddings: list, index):
    """Upsert vectors + metadata to Pinecone in batches."""
    vectors = [
        {
            "id":       chunk["id"],
            "values":   embedding,
            "metadata": chunk["metadata"],
        }
        for chunk, embedding in zip(chunks, embeddings)
    ]

    for i in range(0, len(vectors), BATCH_SIZE):
        batch = vectors[i : i + BATCH_SIZE]
        index.upsert(vectors=batch)
        print(f"  ✅ Upserted batch {i // BATCH_SIZE + 1} ({len(batch)} vectors)")
        time.sleep(0.5)


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

def main():
    print("\n" + "=" * 60)
    print("  FRAUD INTELLIGENCE RAG — Pinecone Ingestion")
    print(f"  Embedding model: Google {EMBEDDING_MODEL} ({EMBEDDING_DIMS} dims)")
    print("=" * 60 + "\n")

    # ── Validate ───────────────────────────────────────────────
    if not GOOGLE_API_KEY:
        raise ValueError(
            "❌ GOOGLE_API_KEY not found.\n"
            "   Get it free at: https://aistudio.google.com\n"
            "   Then add it to your .env file."
        )
    if not PINECONE_API_KEY:
        raise ValueError(
            "❌ PINECONE_API_KEY not found.\n"
            "   Get it free at: https://app.pinecone.io\n"
            "   Then add it to your .env file."
        )
    if not KB_FILE.exists():
        raise FileNotFoundError(
            f"❌ Knowledge base file not found:\n   {KB_FILE}\n\n"
            "   Make sure fraud_intelligence_rag_knowledge_base.md is in this folder."
        )

    # ── Step 1: Parse ──────────────────────────────────────────
    print("📂 Step 1: Parsing knowledge base...")
    chunks = parse_knowledge_base(KB_FILE)
    print(f"   ✅ Found {len(chunks)} chunks\n")

    if len(chunks) == 0:
        print("⚠️  No chunks found. Check the KB file format.")
        return

    # ── Step 2: Embed ──────────────────────────────────────────
    print(f"🔢 Step 2: Generating embeddings via Google REST API ({EMBEDDING_MODEL})...")

    all_embeddings = []
    for chunk in tqdm(chunks, desc="   Embedding chunks"):
        embedding = get_embedding(GOOGLE_API_KEY, chunk["embed_text"])
        all_embeddings.append(embedding)
        time.sleep(0.1)  # stay within free-tier rate limits

    print(f"   ✅ Generated {len(all_embeddings)} embeddings ({EMBEDDING_DIMS} dims each)\n")

    # ── Step 3: Pinecone setup ─────────────────────────────────
    print(f"🌲 Step 3: Connecting to Pinecone...")
    pc = Pinecone(api_key=PINECONE_API_KEY)

    existing = [idx.name for idx in pc.list_indexes()]
    if INDEX_NAME not in existing:
        print(f"   Creating new index: '{INDEX_NAME}' ({EMBEDDING_DIMS} dims, cosine)...")
        pc.create_index(
            name=INDEX_NAME,
            dimension=EMBEDDING_DIMS,
            metric="cosine",
            spec=ServerlessSpec(cloud=CLOUD, region=REGION)
        )
        print(f"   ✅ Index created. Waiting for it to be ready...")
        time.sleep(10)
    else:
        print(f"   \u2705 Index '{INDEX_NAME}' already exists")
        existing_dim = pc.describe_index(INDEX_NAME).dimension
        if existing_dim != EMBEDDING_DIMS:
            print(f"   \u26a0\ufe0f  Dimension mismatch: existing={existing_dim}, required={EMBEDDING_DIMS}")
            print(f"   \U0001f5d1\ufe0f  Deleting old index and recreating with {EMBEDDING_DIMS} dims...")
            pc.delete_index(INDEX_NAME)
            time.sleep(5)
            pc.create_index(
                name=INDEX_NAME,
                dimension=EMBEDDING_DIMS,
                metric="cosine",
                spec=ServerlessSpec(cloud=CLOUD, region=REGION)
            )
            print(f"   \u2705 New index created. Waiting for it to be ready...")
            time.sleep(15)

    index = pc.Index(INDEX_NAME)
    print()

    # ── Step 4: Upsert ─────────────────────────────────────────
    print(f"⬆️  Step 4: Uploading {len(chunks)} vectors to Pinecone...")
    upsert_to_pinecone(chunks, all_embeddings, index)

    # ── Done ───────────────────────────────────────────────────
    time.sleep(2)
    stats = index.describe_index_stats()
    total = stats.get("total_vector_count", "N/A")

    print(f"\n{'='*60}")
    print(f"🎉 DONE!")
    print(f"   Index name   : {INDEX_NAME}")
    print(f"   Total vectors: {total}")
    print(f"   Dimensions   : {EMBEDDING_DIMS}")
    print(f"   Metric       : cosine")
    print(f"   Cost         : $0.00 ✅")
    print(f"{'='*60}")
    print(f"\n🔗 View your index: https://app.pinecone.io\n")


if __name__ == "__main__":
    main()
