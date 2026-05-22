import streamlit as st
import os

def load_css():
    """Loads and injects the custom CSS."""
    css_file = os.path.join(os.path.dirname(__file__), "..", "assets", "style.css")
    if os.path.exists(css_file):
        with open(css_file, "r") as f:
            css = f.read()
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    else:
        st.warning("CSS file not found.")

def render_glass_container(content, key=None):
    """Renders a div with glassmorphism styling."""
    st.markdown(f'<div class="glass-container">{content}</div>', unsafe_allow_html=True)

def render_metric_card(label, value):
    """Renders a custom styled metric card."""
    st.markdown(f'''
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
    ''', unsafe_allow_html=True)

def render_animated_header(text):
    """Renders a futuristic header."""
    st.markdown(f'''
        <h1 style="text-align: center; font-weight: 700; font-size: 3rem; background: linear-gradient(to right, #6366f1, #a855f7, #ec4899); -webkit-background-clip: text; -webkit-text-fill-color: transparent; animation: pulse 3s infinite;">
            {text}
        </h1>
    ''', unsafe_allow_html=True)
