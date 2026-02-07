import streamlit as st
import requests
import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
logger = logging.getLogger(__name__)

API_URL = os.getenv("API_URL", "http://localhost:8000")

# Page configuration
st.set_page_config(
    page_title="Vertical AI - Supply Chain QA",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better appearance
st.markdown("""
    <style>
    .main { padding: 2rem; }
    .stTitle { color: #1f77b4; }
    </style>
""", unsafe_allow_html=True)

st.title("🛡️ Vertical AI: Supply Chain QA Agent")
st.markdown("""
    **Persona:** Alex (QA Engineer)  
    **System:** Connected to Inventory Database & Technical Spec Sheets  
    Ask about stock levels, technical specifications, and compliance all in one query!
""")

# Sidebar for Context & Settings
with st.sidebar:
    st.header("📂 Data Management")
    
    # Check API health
    try:
        health = requests.get(f"{API_URL}/health", timeout=5)
        if health.status_code == 200:
            st.success("✅ API Connected")
        else:
            st.error("❌ API Connection Error")
    except:
        st.error("❌ Cannot reach API. Ensure backend is running on port 8000")
    
    st.divider()
    
    # PDF Upload Section
    st.subheader("Upload Technical Specs")
    uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
    
    if uploaded_file is not None:
        if st.button("📤 Ingest PDF", key="upload_btn"):
            try:
                with st.spinner("Processing PDF..."):
                    files = {
                        "file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")
                    }
                    response = requests.post(
                        f"{API_URL}/upload_pdf",
                        files=files,
                        timeout=30
                    )
                    
                    if response.status_code == 200:
                        st.success("✅ PDF Indexed Successfully!")
                        st.info(response.json().get("message", ""))
                    else:
                        st.error(f"❌ Upload Failed: {response.json().get('detail', 'Unknown error')}")
            except requests.exceptions.Timeout:
                st.error("⏱️ Request timed out. PDF may be too large.")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    st.divider()
    
    # Help section
    with st.expander("💡 Tips & Examples"):
        st.markdown("""
        **Example Queries:**
        - "Do we have any capacitors in stock?"
        - "What are the voltage specs for the HV capacitor?"
        - "Check availability of resistors and their specifications"
        - "Is the CAP-HV-500 ISO compliant?"
        """)

# Main Chat Interface
st.subheader("💬 Chat with Supply Chain Agent")

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input(
    "Ask about inventory or technical specs...",
    key="user_input"
):
    # Add user message to state
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call Backend
    with st.spinner("🔍 Analyzing Specs & Checking Inventory..."):
        try:
            response = requests.post(
                f"{API_URL}/chat",
                json={"query": prompt, "thread_id": "streamlit_session"},
                timeout=30
            )
            
            if response.status_code == 200:
                bot_response = response.json().get("response", "No response received")
                st.session_state.messages.append(
                    {"role": "assistant", "content": bot_response}
                )
                with st.chat_message("assistant"):
                    st.markdown(bot_response)
            else:
                error_msg = response.json().get("detail", "Unknown error")
                st.error(f"❌ API Error: {error_msg}")
                logger.error(f"API Error {response.status_code}: {error_msg}")
        
        except requests.exceptions.Timeout:
            st.error("⏱️ Request timed out. Please try again.")
        except requests.exceptions.ConnectionError:
            st.error(
                "❌ Cannot connect to API. "
                "Please ensure the backend is running on http://localhost:8000"
            )
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            logger.error(f"Chat error: {e}")

# Footer
st.divider()
st.markdown(
    "**Vertical AI Agent** | Powered by LangGraph, FAISS & OpenAI",
    help="https://github.com/your-repo"
)