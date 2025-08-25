# services/drive_service.py
from config.credentials import DRIVE_MCP_URL
import requests

def fetch_drive_data():
    """Fetch Google Drive content via MCP server or return mock data"""
    try:
        if DRIVE_MCP_URL and DRIVE_MCP_URL != "your_drive_mcp_url":
            response = requests.get(DRIVE_MCP_URL, timeout=10)
            if response.status_code == 200:
                # Parse the response and return structured data
                data = response.json() if response.headers.get('content-type', '').startswith('application/json') else response.text
                return [{"title": str(item), "type": "document", "source": "drive"} for item in data]
            else:
                print(f"Drive MCP server returned status {response.status_code}")
                return get_mock_drive_data()
        else:
            return get_mock_drive_data()
    except Exception as e:
        print(f"Error fetching Drive data: {e}")
        return get_mock_drive_data()

def get_mock_drive_data():
    """Return mock Google Drive data for testing"""
    return [
        {"title": "Python Programming Guide.pdf", "type": "document", "source": "drive", "size": "2.5 MB"},
        {"title": "Data Analysis Workbook.xlsx", "type": "spreadsheet", "source": "drive", "size": "1.8 MB"},
        {"title": "Web Development Notes.docx", "type": "document", "source": "drive", "size": "950 KB"},
        {"title": "Machine Learning Resources.pptx", "type": "presentation", "source": "drive", "size": "3.2 MB"},
        {"title": "Project Requirements.txt", "type": "text", "source": "drive", "size": "15 KB"}
    ]
