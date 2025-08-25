import streamlit as st
from services.gemini_api import get_learning_path
from services.youtube_service import fetch_youtube_data
from services.drive_service import fetch_drive_data
from services.notion_service import fetch_notion_data
from utils.content_parser import parse_content

st.set_page_config(
    page_title="AI Learning Path Generator",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Learning Path Generator")
st.markdown("Generate personalized learning paths using AI and your content from YouTube, Google Drive, and Notion!")

# Sidebar for configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    st.info("Make sure to update your .env file with your API keys and MCP URLs")
    
    # Display current configuration status
    from config.credentials import GEMINI_API_KEY, YOUTUBE_MCP_URL, DRIVE_MCP_URL, NOTION_MCP_URL
    
    if GEMINI_API_KEY and GEMINI_API_KEY != "your_gemini_key_here":
        st.success("✅ Gemini API Key configured")
    else:
        st.error("❌ Gemini API Key not configured")
        
    if YOUTUBE_MCP_URL and YOUTUBE_MCP_URL != "your_youtube_mcp_url":
        st.success("✅ YouTube MCP URL configured")
    else:
        st.warning("⚠️ YouTube MCP URL not configured")
        
    if DRIVE_MCP_URL and DRIVE_MCP_URL != "your_drive_mcp_url":
        st.success("✅ Drive MCP URL configured")
    else:
        st.warning("⚠️ Drive MCP URL not configured")
        
    if NOTION_MCP_URL and NOTION_MCP_URL != "your_notion_mcp_url":
        st.success("✅ Notion MCP URL configured")
    else:
        st.warning("⚠️ Notion MCP URL not configured")

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    goal = st.text_input("🎯 Enter your learning goal:", 
                        placeholder="e.g., Learn Python for data science, Master web development, Understand machine learning")
    
    if st.button("🚀 Generate Learning Path", type="primary", use_container_width=True):
        if goal:
            with st.spinner("🔄 Fetching content from your sources..."):
                try:
                    # Fetch content from different sources
                    yt_content = fetch_youtube_data()
                    drive_content = fetch_drive_data()
                    notion_content = fetch_notion_data()
                    
                    all_content = yt_content + drive_content + notion_content
                    
                    if all_content:
                        st.success(f"✅ Fetched {len(all_content)} content items")
                        
                        with st.spinner("🤖 Generating learning path with Gemini AI..."):
                            learning_path = get_learning_path(goal, all_content)
                            
                        if learning_path and not learning_path[0].startswith("Error"):
                            st.success("🎉 Here is your personalized learning path:")
                            
                            # Display learning path in a nice format
                            for idx, step in enumerate(learning_path, 1):
                                if step.strip():  # Only show non-empty steps
                                    st.markdown(f"""
                                    <div style="background-color: #f0f2f6; padding: 15px; border-radius: 10px; margin: 10px 0;">
                                        <h4>📖 Step {idx}</h4>
                                        <p>{step}</p>
                                    </div>
                                    """, unsafe_allow_html=True)
                        else:
                            st.error("❌ Error generating learning path. Please check your Gemini API key.")
                    else:
                        st.warning("⚠️ No content found. Please check your MCP server configurations.")
                        
                except Exception as e:
                    st.error(f"❌ An error occurred: {str(e)}")
                    st.info("💡 Make sure all your API keys and MCP URLs are properly configured in the .env file")
        else:
            st.warning("⚠️ Please enter a learning goal first!")

with col2:
    st.header("📋 Content Sources")
    
    # Show sample content from each source
    with st.expander("📺 YouTube Content", expanded=True):
        try:
            yt_sample = fetch_youtube_data()
            if yt_sample:
                for item in yt_sample[:3]:  # Show first 3 items
                    st.write(f"• {item.get('title', 'Untitled')}")
            else:
                st.info("No YouTube content available")
        except:
            st.info("YouTube service not configured")
    
    with st.expander("📁 Drive Content", expanded=True):
        try:
            drive_sample = fetch_drive_data()
            if drive_sample:
                for item in drive_sample[:3]:  # Show first 3 items
                    st.write(f"• {item.get('title', 'Untitled')}")
            else:
                st.info("No Drive content available")
        except:
            st.info("Drive service not configured")
    
    with st.expander("📝 Notion Content", expanded=True):
        try:
            notion_sample = fetch_notion_data()
            if notion_sample:
                for item in notion_sample[:3]:  # Show first 3 items
                    st.write(f"• {item.get('title', 'Untitled')}")
            else:
                st.info("No Notion content available")
        except:
            st.info("Notion service not configured")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666;">
    <p>Built with ❤️ using Streamlit, Gemini AI, and MCP Servers</p>
    <p>Configure your API keys in the .env file to get started!</p>
</div>
""", unsafe_allow_html=True)
