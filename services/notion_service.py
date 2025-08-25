# services/notion_service.py
from config.credentials import NOTION_MCP_URL
import requests

def fetch_notion_data():
    """Fetch Notion content via MCP server or return mock data"""
    try:
        if NOTION_MCP_URL and NOTION_MCP_URL != "your_notion_mcp_url":
            response = requests.get(NOTION_MCP_URL, timeout=10)
            if response.status_code == 200:
                # Parse the response and return structured data
                data = response.json() if response.headers.get('content-type', '').startswith('application/json') else response.text
                return [{"title": str(item), "type": "page", "source": "notion"} for item in data]
            else:
                print(f"Notion MCP server returned status {response.status_code}")
                return get_mock_notion_data()
        else:
            return get_mock_notion_data()
    except Exception as e:
        print(f"Error fetching Notion data: {e}")
        return get_mock_notion_data()

def get_mock_notion_data():
    """Return mock Notion data for testing"""
    return [
        {"title": "Learning Path Template", "type": "page", "source": "notion", "last_edited": "2024-08-13"},
        {"title": "Study Notes - Python", "type": "page", "source": "notion", "last_edited": "2024-08-12"},
        {"title": "Project Ideas Database", "type": "database", "source": "notion", "last_edited": "2024-08-11"},
        {"title": "Resources Collection", "type": "page", "source": "notion", "last_edited": "2024-08-10"},
        {"title": "Progress Tracker", "type": "page", "source": "notion", "last_edited": "2024-08-09"}
    ]
