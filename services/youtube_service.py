# services/youtube_service.py
from config.credentials import YOUTUBE_MCP_URL
import requests

def fetch_youtube_data():
    """Fetch YouTube content via MCP server or return mock data"""
    try:
        if YOUTUBE_MCP_URL and YOUTUBE_MCP_URL != "your_youtube_mcp_url":
            response = requests.get(YOUTUBE_MCP_URL, timeout=10)
            if response.status_code == 200:
                # Parse the response and return structured data
                data = response.json() if response.headers.get('content-type', '').startswith('application/json') else response.text
                return [{"title": str(item), "type": "video", "source": "youtube"} for item in data]
            else:
                print(f"YouTube MCP server returned status {response.status_code}")
                return get_mock_youtube_data()
        else:
            return get_mock_youtube_data()
    except Exception as e:
        print(f"Error fetching YouTube data: {e}")
        return get_mock_youtube_data()

def get_mock_youtube_data():
    """Return mock YouTube data for testing"""
    return [
        {"title": "Python for Beginners - Full Course", "type": "video", "source": "youtube", "duration": "4:20:15"},
        {"title": "Data Science Fundamentals", "type": "video", "source": "youtube", "duration": "2:15:30"},
        {"title": "Machine Learning Basics", "type": "video", "source": "youtube", "duration": "1:45:20"},
        {"title": "Web Development Tutorial", "type": "video", "source": "youtube", "duration": "3:10:45"},
        {"title": "SQL Database Management", "type": "video", "source": "youtube", "duration": "1:30:10"}
    ]

