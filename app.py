import streamlit as st
from dotenv import load_dotenv

# Must be the first Streamlit command
st.set_page_config(
    page_title="AeroCode AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

import os
from utils.ui import load_css, render_animated_header
from components.dashboard import render_dashboard
from components.code_reviewer import render_code_reviewer
from components.chat import render_chat

# Load environment variables
load_dotenv()

def main():
    # Load custom styles
    load_css()

    # Top-level branding
    col_logo, col_nav = st.columns([1, 3])
    with col_logo:
        st.markdown("<div style='margin-top: 10px; font-size: 1.8rem; font-weight: 800; background: linear-gradient(to right, #00f2fe, #4facfe); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>⚡ AeroCode AI</div>", unsafe_allow_html=True)
    
    with col_nav:
        # Centered horizontal navigation
        selected_page = st.radio(
            "Navigation",
            ["Code Review", "Analytics Dashboard", "Chat with Code"],
            horizontal=True,
            label_visibility="collapsed"
        )

    st.markdown("---")

    if selected_page == "Code Review":
        render_code_reviewer()
    elif selected_page == "Analytics Dashboard":
        result = st.session_state.get('analysis_result', None)
        render_dashboard(result)
    elif selected_page == "Chat with Code":
        render_chat()
        
    st.markdown("---")
    st.markdown("<div style='font-size: 0.8rem; color: #64748b; text-align: center;'>Powered by Groq & LLaMA 3 | AeroCode AI Platform</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()
