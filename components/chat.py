import streamlit as st
from utils.groq_client import chat_with_code

def render_chat():
    st.markdown("### 💬 Chat with Code")
    
    if 'analyzed_code' not in st.session_state:
        st.info("Analyze some code first to start chatting about it.")
        return

    if 'chat_history' not in st.session_state:
        st.session_state['chat_history'] = [
            {"role": "system", "content": f"You are a helpful AI assistant. The user has provided the following code for context:\n```python\n{st.session_state['analyzed_code']}\n```\nAnswer questions about this code."}
        ]

    # Display chat messages (skip system prompt)
    for msg in st.session_state['chat_history'][1:]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Ask a question about the code..."):
        st.session_state['chat_history'].append({"role": "user", "content": prompt})
        
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = chat_with_code(st.session_state['chat_history'])
                if response:
                    st.markdown(response)
                    st.session_state['chat_history'].append({"role": "assistant", "content": response})
