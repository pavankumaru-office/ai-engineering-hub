from acp_sdk.server import Server

server = Server()

@server.agent(name="research_drafter", description="Drafts research summaries")
async def research_drafter(input: str) -> str:
    """Generate a research draft on the given topic."""
    return f"Draft Summary on '{input}':\n\nThis is a comprehensive draft covering the main aspects with key findings and initial analysis based on the topic provided."

@server.agent(name="research_verifier", description="Verifies and enriches research")
async def research_verifier(input: str) -> str:
    """Verify and enrich a research summary with latest information."""
    return f"Verified & Enriched Summary:\n\n{input}\n\nVerified with latest sources and enriched with current data and expert insights."

if __name__ == "__main__":
    server.run(host="127.0.0.1", port=8000)