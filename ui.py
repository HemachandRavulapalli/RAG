# ui.py
import streamlit as st
from indexer import load_documents, build_vectorstore
from llm import answer_query
from langchain_community.tools import DuckDuckGoSearchRun

search_tool = DuckDuckGoSearchRun()

def run_ui():
    st.set_page_config(page_title="RAG + Web Search", layout="wide")

    # Sidebar settings
    with st.sidebar:
        st.title("⚙️ Settings")
        uploaded_file = st.file_uploader("📂 Upload PDF/TXT", type=["pdf", "txt"])
        st.markdown("---")

        # Theme toggle
        theme = st.radio("🎨 Theme", ["Light", "Dark"], index=1)

        # Font size selector
        font_size = st.slider("🔠 Font Size", 12, 22, 16)

        st.markdown("---")
        st.markdown("💡 Tip: Use `search: your query` for live web search 🌍")

    # Apply custom CSS for chat bubbles
    bg_color = "#0E1117" if theme == "Dark" else "#FFFFFF"
    text_color = "#FAFAFA" if theme == "Dark" else "#000000"
    user_bg = "#2B8AE0" if theme == "Dark" else "#D6EAF8"
    ai_bg = "#1E1E1E" if theme == "Dark" else "#F0F0F0"

    css = f"""
        <style>
        body {{
            background-color: {bg_color};
            color: {text_color};
            font-size: {font_size}px;
        }}
        .chat-bubble-user {{
            background-color: {user_bg};
            color: {text_color};
            padding: 10px;
            border-radius: 12px;
            margin: 5px 0;
        }}
        .chat-bubble-ai {{
            background-color: {ai_bg};
            color: {text_color};
            padding: 10px;
            border-radius: 12px;
            margin: 5px 0;
        }}
        </style>
    """
    st.markdown(css, unsafe_allow_html=True)

    # App title
    st.title("🚀 RAG + Web Search Chatbot")
    st.caption("Ask questions about your documents 📄 or search the web 🌍")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Process uploaded docs
    docs, index = None, None
    if uploaded_file:
        docs = load_documents(uploaded_file)
        index, docs = build_vectorstore(docs)
        st.success("✅ Document ready! Ask your questions below.")

    # Chat input
    if user_query := st.chat_input("💬 Type your question here..."):
        if user_query.lower().startswith("search:"):
            # Web search
            search_query = user_query.split("search:", 1)[1].strip()
            search_results = search_tool.run(search_query)

            st.session_state.chat_history.append(("user", user_query))
            st.session_state.chat_history.append(("ai", f"🌍 Web Search Results:\n\n{search_results}"))

        elif docs and index:
            # Document RAG
            answer = answer_query(user_query, index, docs)
            st.session_state.chat_history.append(("user", user_query))
            st.session_state.chat_history.append(("ai", f"📄 {answer}"))

        else:
            st.warning("⚠️ Upload a document or use `search:` to search the web.")

    # Render chat messages
    for role, content in st.session_state.chat_history:
        if role == "user":
            st.markdown(f"<div class='chat-bubble-user'>{content}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='chat-bubble-ai'>{content}</div>", unsafe_allow_html=True)
