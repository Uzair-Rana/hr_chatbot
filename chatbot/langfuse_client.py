import requests

LANGFUSE_URL = "https://api.langfuse.io/v1/trace"
LANGFUSE_TOKEN = "pk-lf-c31c7388-f004-4ef5-a6d2-12fb51b24f27"

def log_trace_to_langfuse(trace_id, agent, retrieved_docs, prompt, response):
    payload = {
        "traceId": trace_id,
        "agent": agent,
        "retrievedDocs": retrieved_docs,
        "promptSnippet": prompt[:200],
        "response": response
    }

    headers = {"Authorization": f"Bearer {LANGFUSE_TOKEN}"}

    try:
        requests.post(LANGFUSE_URL, json=payload, headers=headers)
    except Exception:
        pass  # fail silently for now
