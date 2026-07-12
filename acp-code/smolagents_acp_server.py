from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class RunRequest(BaseModel):
    agent_name: str
    input: list
    mode: str
    session_id: Optional[str] = None
    session: Optional[dict] = None

@app.post("/runs")
async def handle_run(body: RunRequest):
    """Handle agent run requests."""
    if body.agent_name == "research_verifier":
        content = body.input[0]["parts"][0]["content"] if body.input else "No input"
        result = f"VERIFIED & ENRICHED SUMMARY\n\nOriginal: {content}\n\nVerification: ✓ Verified\nEnhanced: Additional insights added"
    else:
        result = "Unknown agent"
    
    return {
        "id": "run-456",
        "status": "completed",
        "output": [{"parts": [{"content": result}]}]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)