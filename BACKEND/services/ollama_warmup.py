import requests

def warmup_ollama():
    try:
        requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "mistral",
                "prompt": "warmup",
                "stream": False
            },
            timeout=600   # ⬅ 10 minutes
        )
        print("🔥 Ollama (Mistral) warmed up successfully")
    except Exception as e:
        print("❌ Ollama warmup failed:", e)
