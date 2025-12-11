import requests
import json
import time

def ask_llm_cli(prompt, timeout=300, json_mode=False):
    start_time = time.time()
    try:
        print(f"👉 Sending request to Ollama API (Model=llama3.2, JSON={json_mode})...", flush=True)
        
        url = "http://localhost:11434/api/generate"
        payload = {
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
        if json_mode:
            payload["format"] = "json"
        
        response = requests.post(url, json=payload, timeout=timeout)
        response.raise_for_status()
        
        result = response.json()
        duration = time.time() - start_time
        print(f"👉 Ollama API responded in {duration:.2f}s", flush=True)
        
        return result.get("response", "").strip()

    except Exception as e:
        print(f"❌ LLM Error after {time.time() - start_time:.2f}s: {e}", flush=True)
        return f"Local LLM Error: {str(e)}"
