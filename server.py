"""Remote MCP server that lets Claude ask Gemini a question."""
import os

from google import genai
from mcp.server.fastmcp import FastMCP

# Both values come from the hosting service's environment variables.
SECRET = os.environ["MCP_SECRET"]  # long random text that keeps strangers out
client = genai.Client()            # reads GEMINI_API_KEY
MODEL = os.environ.get("GEMINI_MODEL", "gemini-4-hydrogen")

mcp = FastMCP(
    "Gemini bridge",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", "8000")),
    stateless_http=True,
    streamable_http_path=f"/{SECRET}/mcp",
)


@mcp.tool()
async def ask_gemini(prompt: str) -> str:
    """Send a prompt to Google's Gemini model and return its reply."""
    interaction = await client.aio.interactions.create(model=MODEL, input=prompt)
    return interaction.output_text


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
