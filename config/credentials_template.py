import os
from dotenv import load_dotenv

load_dotenv()

# Copy this file to credentials.py and fill in your actual API keys
# Or set these as environment variables in a .env file

PIPEDREAM_API_KEY = os.getenv("PIPEDREAM_API_KEY", "your_pipedream_api_key_here")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "your_gemini_api_key_here")
YOUTUBE_MCP_URL = os.getenv("YOUTUBE_MCP_URL", "your_youtube_mcp_url")
DRIVE_MCP_URL = os.getenv("DRIVE_MCP_URL", "your_drive_mcp_url")
NOTION_MCP_URL = os.getenv("NOTION_MCP_URL", "your_notion_mcp_url")
