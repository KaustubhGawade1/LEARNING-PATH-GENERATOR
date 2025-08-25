# 📚 AI Learning Path Generator

An intelligent application that generates personalized learning paths using Gemini AI, integrating content from YouTube, Google Drive, and Notion through MCP (Model Context Protocol) servers.

## ✨ Features

- **AI-Powered Learning Paths**: Generate personalized learning paths using Google's Gemini AI
- **Multi-Source Integration**: Pull content from YouTube, Google Drive, and Notion
- **Beautiful UI**: Modern, responsive interface built with Streamlit
- **MCP Server Support**: Integration with Pipedream MCP servers for external data
- **Mock Data Support**: Test the application with sample data before configuring real APIs

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- Gemini AI API Key
- Pipedream MCP Server URLs (optional, for real data)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/learning-path-generator.git
   cd learning-path-generator
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure credentials**
   
   **Option A: Environment Variables (Recommended)**
   Create a `.env` file in the root directory:
   ```env
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   YOUTUBE_MCP_URL=your_youtube_mcp_server_url
   DRIVE_MCP_URL=your_drive_mcp_server_url
   NOTION_MCP_URL=your_notion_mcp_server_url
   ```
   
   **Option B: Direct Configuration**
   Copy the template and fill in your keys:
   ```bash
   cp config/credentials_template.py config/credentials.py
   # Edit config/credentials.py with your actual API keys
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

## 🔑 Getting API Keys

### Gemini AI API Key

1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account
3. Click "Get API key" in the left sidebar
4. Click "Create API Key" → "Create API Key in New Project"
5. Copy the generated API key

### Pipedream MCP Servers (Optional)

1. **YouTube Data MCP Server**
   - Navigate to [YouTube Data MCP Server](https://pipedream.com/apps/youtube-data-mcp-server)
   - Sign in with Google account
   - Grant required permissions
   - Copy the MCP server URL

2. **Google Drive MCP Server**
   - Navigate to [Google Drive MCP Server](https://pipedream.com/apps/google-drive-mcp-server)
   - Follow similar setup process
   - Copy the MCP server URL

3. **Notion MCP Server**
   - Navigate to [Notion MCP Server](https://pipedream.com/apps/notion-mcp-server)
   - Follow similar setup process
   - Copy the MCP server URL

## 🎯 Usage

1. **Enter Learning Goal**: Type your learning objective (e.g., "Learn Python for data science")
2. **Generate Path**: Click the "Generate Learning Path" button
3. **View Results**: The AI will create a personalized learning path based on available content
4. **Monitor Sources**: Check the sidebar to see configuration status and content previews

## 🏗️ Project Structure

```
learning-path-generator/
├── app.py                 # Main Streamlit application
├── config/
│   ├── credentials.py     # API key configuration (gitignored)
│   └── credentials_template.py # Template for credentials
├── services/
│   ├── gemini_api.py      # Gemini AI integration
│   ├── youtube_service.py # YouTube content fetching
│   ├── drive_service.py   # Google Drive integration
│   └── notion_service.py  # Notion integration
├── utils/
│   ├── content_parser.py  # Content processing utilities
│   └── learning_path_builder.py # Path generation logic
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GEMINI_API_KEY` | Your Gemini AI API key | ✅ Yes |
| `YOUTUBE_MCP_URL` | YouTube MCP server URL | ❌ No (uses mock data) |
| `DRIVE_MCP_URL` | Google Drive MCP server URL | ❌ No (uses mock data) |
| `NOTION_MCP_URL` | Notion MCP server URL | ❌ No (uses mock data) |

### Mock Data

The application includes mock data for testing purposes. When MCP URLs are not configured, it will use sample content to demonstrate functionality.

## 🚨 Troubleshooting

### Common Issues

1. **"Gemini API Key not configured"**
   - Ensure your `.env` file contains a valid `GEMINI_API_KEY`
   - Restart the application after updating the `.env` file

2. **"No content found"**
   - Check your MCP server URLs in the `.env` file
   - Verify MCP servers are running and accessible
   - Check the sidebar for configuration status

3. **Import errors**
   - Ensure you're in the correct directory
   - Activate the virtual environment
   - Install dependencies with `pip install -r requirements.txt`

### Debug Mode

Run with debug information:
```bash
streamlit run app.py --logger.level debug
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Powered by [Google Gemini AI](https://ai.google.dev/)
- MCP integration via [Pipedream](https://pipedream.com/)

## 📞 Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Review the configuration requirements
3. Ensure all dependencies are properly installed
4. Verify your API keys and MCP server URLs
5. Open an issue on GitHub

---

**Happy Learning! 🎓**

