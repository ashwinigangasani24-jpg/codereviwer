import os
from groq import Groq
import streamlit as st
import json

def get_groq_client():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key or api_key == "your_groq_api_key_here":
        st.error("Groq API Key is missing. Please set GROQ_API_KEY in your .env file.")
        return None
    return Groq(api_key=api_key)

def analyze_code(code: str, model="llama-3.3-70b-versatile"):
    client = get_groq_client()
    if not client:
        return None

    prompt = f"""
    You are an expert, futuristic AI Code Reviewer for AeroCode AI. Analyze the following code.
    Provide your response strictly in the following JSON format:
    {{
        "vulnerabilities": ["issue 1", "issue 2"],
        "performance_issues": ["issue 1"],
        "readability_score": 85,
        "architecture_score": 90,
        "time_complexity": "O(N)",
        "security_risk_level": "Low", 
        "overall_summary": "A brief summary of the code quality.",
        "suggested_improvements": ["improvement 1", "improvement 2"]
    }}
    Ensure 'security_risk_level' is exactly one of: Low, Medium, High, Critical.

    Code to analyze:
    ```
    {code}
    ```
    """

    try:
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=model,
            response_format={"type": "json_object"},
            temperature=0.2,
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        st.error(f"Error during code analysis: {e}")
        return None

def generate_fix(code: str, issue: str, model="llama-3.3-70b-versatile"):
    client = get_groq_client()
    if not client:
        return None

    prompt = f"""
    You are an expert AI Developer. I have the following code:
    ```
    {code}
    ```
    It has the following issue: "{issue}".
    Please provide ONLY the corrected code without any markdown blocks or explanations, just the raw code.
    """

    try:
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=model,
            temperature=0.2,
        )
        result = response.choices[0].message.content
        if result.startswith("```"):
            result = result.split("\n", 1)[-1]
            if result.endswith("```"):
                result = result.rsplit("\n", 1)[0]
            elif result.endswith("```\n"):
                result = result.rsplit("\n", 1)[0]
        return result.strip()
    except Exception as e:
        st.error(f"Error generating fix: {e}")
        return None

def chat_with_code(messages, model="llama-3.3-70b-versatile"):
    client = get_groq_client()
    if not client:
        return None
    
    try:
        response = client.chat.completions.create(
            messages=messages,
            model=model,
            temperature=0.5,
        )
        return response.choices[0].message.content
    except Exception as e:
        st.error(f"Error in chat: {e}")
        return None
