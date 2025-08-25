from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import time
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response

app = FastAPI(title="AI Web Service")

class InferenceRequest(BaseModel):
    text: str

# Prometheus metrics
REQUESTS = Counter("ai_requests_total", "Total inference requests")
LATENCY = Histogram("ai_infer_latency_seconds", "Latency for inference (s)")

# Mock lightweight "AI" function — replace with real model entrypoint
def simple_ai_infer(text: str):
    # Simulate CPU work
    time.sleep(0.2)
    return {"input": text, "summary": text[:100], "length": len(text)}

@app.post("/infer")
def infer(req: InferenceRequest):
    if not req.text:
        raise HTTPException(status_code=400, detail="text is required")
    REQUESTS.inc()
    with LATENCY.time():
        result = simple_ai_infer(req.text)
    return {"status": "ok", "result": result}

@app.get("/health")
def health():
    return {"status":"healthy"}

@app.get("/metrics")
def metrics():
    data = generate_latest()
    return Response(content=data, media_type=CONTENT_TYPE_LATEST)
