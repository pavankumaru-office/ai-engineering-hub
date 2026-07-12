import asyncio
import httpx
import json

async def run_workflow() -> None:
    async with httpx.AsyncClient() as client:
        topic = "Impact of climate change on agriculture in 2025."
        
        # Call drafter on port 8000
        payload_drafter = {
            "agent_name": "research_drafter",
            "session_id": None,
            "session": None,
            "input": [
                {
                    "role": "user",
                    "parts": [
                        {
                            "content_type": "text/plain",
                            "content": topic
                        }
                    ]
                }
            ],
            "mode": "sync"
        }
        
        response1 = await client.post("http://localhost:8000/runs", json=payload_drafter)
        print(f"\nDraft Response:\n{response1.text}\n")
        
        # Call verifier on port 8001
        payload_verifier = {
            "agent_name": "research_verifier",
            "session_id": None,
            "session": None,
            "input": [
                {
                    "role": "user",
                    "parts": [
                        {
                            "content_type": "text/plain",
                            "content": topic
                        }
                    ]
                }
            ],
            "mode": "sync"
        }
        
        response2 = await client.post("http://localhost:8001/runs", json=payload_verifier)
        print(f"\nVerified Response:\n{response2.text}\n")

if __name__ == "__main__":
    asyncio.run(run_workflow())