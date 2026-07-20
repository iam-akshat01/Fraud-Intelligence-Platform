# 🚀 Fraud Intelligence RAG — Pinecone Setup Guide

## What's in this folder

```
fraud-intelligence-rag/
├── ingest_to_pinecone.py                      ← main script (run this)
├── fraud_intelligence_rag_knowledge_base.md   ← copy this here (see Step 2)
├── requirements.txt                           ← Python packages
├── .env.example                               ← rename to .env and fill in your keys
└── README.md                                  ← this file
```

---

## Step 1 — Install Python packages

Open Command Prompt or PowerShell in this folder and run:

```bash
pip install -r requirements.txt
```

Packages installed:
- `google-generativeai` — for free embeddings via Google Gemini
- `pinecone-client` — to connect to Pinecone
- `python-dotenv` — to read your `.env` file
- `tqdm` — progress bar while embedding

---

## Step 2 — Copy the Knowledge Base file

Copy the `.md` file into this folder:

```
From: C:\Users\hp\.gemini\antigravity\brain\e347309f-2cfd-44bd-b3a4-efff22783600\fraud_intelligence_rag_knowledge_base.md
To:   (this folder)
```

> ⚠️ The `.gemini` folder is hidden. In File Explorer go to:
> **View → Show → Hidden items**

---

## Step 3 — Get your API keys (both free)

### Google API Key (for embeddings — FREE)
1. Go to → https://aistudio.google.com
2. Sign in with your Google account
3. Click **"Get API Key"** → **"Create API key in new project"**
4. Copy the key (looks like `AIzaSy-xxxxxxxxxxxx`)

### Pinecone API Key (for vector database — FREE tier)
1. Go to → https://app.pinecone.io
2. Sign up / log in
3. Go to **API Keys** section
4. Copy your key

---

## Step 4 — Set up your .env file

1. Rename `.env.example` → `.env`
2. Open `.env` and fill in:

```env
GOOGLE_API_KEY=AIzaSy-your-key-here
PINECONE_API_KEY=your-pinecone-key-here
PINECONE_INDEX_NAME=fraud-intelligence
PINECONE_CLOUD=aws
PINECONE_REGION=us-east-1
```

---

## Step 5 — Run the script

```bash
python ingest_to_pinecone.py
```

The script will:
1. Parse **127 knowledge chunks** from the markdown file
2. Generate embeddings using **Google Gemini `text-embedding-004`** (768 dims)
3. Create a Pinecone serverless index called `fraud-intelligence`
4. Upload all 127 vectors with full metadata

**Expected time:** ~2-3 minutes
**Cost:** $0.00 ✅

---

## Step 6 — Verify in Pinecone

Go to https://app.pinecone.io → your index → you should see **127 vectors**.

You can query it like this:
```python
import google.generativeai as genai
from pinecone import Pinecone

genai.configure(api_key="YOUR_GOOGLE_API_KEY")
pc = Pinecone(api_key="YOUR_PINECONE_API_KEY")
index = pc.Index("fraud-intelligence")

# Embed your query
query = "What is digital arrest scam?"
result = genai.embed_content(
    model="models/text-embedding-004",
    content=query,
    task_type="retrieval_query"   # note: "query" not "document"
)

# Search Pinecone
results = index.query(
    vector=result["embedding"],
    top_k=5,
    include_metadata=True,
    filter={"authority_level": "Tier 1"}  # optional filter
)

for match in results["matches"]:
    print(match["metadata"]["title"], "→ score:", match["score"])
```

---

## Troubleshooting

| Error | Fix |
|-------|-----|
| `GOOGLE_API_KEY not found` | Make sure `.env` exists (not `.env.example`) |
| `No chunks found` | Make sure the `.md` file is in this folder |
| `Pinecone 401 Unauthorized` | Check your Pinecone API key is correct |
| `429 Resource exhausted` | You hit the rate limit — wait 60 seconds and re-run |
| `FileNotFoundError` | The `.md` file is missing from this folder |
