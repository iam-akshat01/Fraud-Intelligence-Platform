import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")
BASE = "https://generativelanguage.googleapis.com"

# The actual available embedding models found from ListModels
models_to_test = [
    "models/gemini-embedding-001",
    "models/gemini-embedding-2-preview",
    "models/gemini-embedding-2",
]

test_text = "This is a fraud intelligence test for embedding dimensions."

print("Testing confirmed embedding models...\n")
for model in models_to_test:
    url = f"{BASE}/v1beta/{model}:embedContent"
    body = {
        "model": model,
        "content": {"parts": [{"text": test_text}]},
        "taskType": "RETRIEVAL_DOCUMENT"
    }
    resp = requests.post(url, params={"key": API_KEY},
                        headers={"Content-Type": "application/json"},
                        json=body)
    if resp.status_code == 200:
        vals = resp.json().get("embedding", {}).get("values", [])
        print(f"SUCCESS: {model}")
        print(f"  Dimensions: {len(vals)}")
        print(f"  First 5 values: {vals[:5]}")
    else:
        err = resp.json().get("error", {}).get("message", resp.text[:100])
        print(f"FAILED: {model} -> {resp.status_code}: {err}")
    print()
