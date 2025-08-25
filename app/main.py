from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import time

app = FastAPI(title="AI Web Service")

class InferenceRequest(BaseModel):
    text: str

# Mock lightweight "AI" function — replace with real model entrypoint
def simple_ai_infer(text: str):
    # Simulate CPU work
    time.sleep(0.2)
    return {"input": text, "summary": text[:100], "length": len(text)}

@app.post("/infer")
def infer(req: InferenceRequest):
    if not req.text:
        raise HTTPException(status_code=400, detail="text is required")
    result = simple_ai_infer(req.text)
    return {"status": "ok", "result": result}

@app.get("/health")
def health():
    return {"status":"healthy"}
