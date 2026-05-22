import streamlit as st
import json
from utils.groq_client import analyze_code, generate_fix

def render_code_reviewer():
    st.markdown("### ⚡ AeroCode Editor & Review")
    
    code_input = st.text_area("Paste your Python code here:", height=300, key="code_input_area", placeholder="def hello_world():\n    print('Hello World')")
    
    col_btn1, col_btn2 = st.columns([1, 4])
    with col_btn1:
        analyze_btn = st.button("🚀 Analyze Code", key="analyze_btn")

    if analyze_btn:
        if not code_input.strip():
            st.warning("Please paste some code first.")
            return

        with st.spinner("Analyzing code with AeroCode AI..."):
            result = analyze_code(code_input)
            if result:
                st.session_state['analysis_result'] = result
                st.session_state['analyzed_code'] = code_input
                st.success("Analysis Complete!")
                st.rerun()

    if 'analysis_result' in st.session_state:
        result = st.session_state['analysis_result']
        
        st.markdown("---")
        
        col_hdr1, col_hdr2 = st.columns([4, 1])
        with col_hdr1:
            st.markdown("### 🔍 AeroCode Report")
        with col_hdr2:
            report_md = generate_markdown_report(result)
            st.download_button(
                label="📥 Export Report",
                data=report_md,
                file_name="aerocode_report.md",
                mime="text/markdown"
            )
        
        # Badges
        risk = result.get('security_risk_level', 'Unknown')
        risk_class = f"badge-{risk.lower()}" if risk.lower() in ['low', 'medium', 'high', 'critical'] else "badge-medium"
        
        comp = result.get('time_complexity', 'N/A')
        
        st.markdown(f"""
            <div style='display: flex; gap: 10px; margin-bottom: 15px;'>
                <span class='{risk_class}'>Risk: {risk}</span>
                <span class='badge-low'>Complexity: {comp}</span>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"<div class='glass-container'><strong>Executive Summary:</strong> {result.get('overall_summary', 'N/A')}</div>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("<h4 style='color: #ef4444;'>🚨 Vulnerabilities</h4>", unsafe_allow_html=True)
            vulns = result.get('vulnerabilities', [])
            if not vulns:
                st.markdown("✅ No vulnerabilities found.")
            else:
                for idx, v in enumerate(vulns):
                    st.markdown(f"- {v}")
                    if st.button(f"Generate Fix", key=f"fix_v_{idx}"):
                        fix_code(st.session_state['analyzed_code'], v)

        with col2:
            st.markdown("<h4 style='color: #fb923c;'>⚡ Performance Issues</h4>", unsafe_allow_html=True)
            perfs = result.get('performance_issues', [])
            if not perfs:
                st.markdown("✅ No performance issues found.")
            else:
                for idx, p in enumerate(perfs):
                    st.markdown(f"- {p}")
                    if st.button(f"Generate Fix", key=f"fix_p_{idx}"):
                        fix_code(st.session_state['analyzed_code'], p)

        st.markdown("---")
        st.markdown("<h4 style='color: #00f2fe;'>💡 Suggested Improvements</h4>", unsafe_allow_html=True)
        suggs = result.get('suggested_improvements', [])
        for s in suggs:
            st.markdown(f"- {s}")


def fix_code(code, issue):
    st.markdown("---")
    st.markdown("#### 🛠️ AI Generated Fix")
    with st.spinner("Generating fix..."):
        fixed_code = generate_fix(code, issue)
        if fixed_code:
            st.markdown("Here is the suggested fix. You can copy and apply it.")
            st.code(fixed_code, language="python")
        else:
            st.error("Failed to generate a fix.")

def generate_markdown_report(result):
    md = "# AeroCode AI Code Review Report\n\n"
    md += f"**Overall Summary:** {result.get('overall_summary', 'N/A')}\n\n"
    md += f"**Security Risk Level:** {result.get('security_risk_level', 'N/A')}\n"
    md += f"**Time Complexity:** {result.get('time_complexity', 'N/A')}\n"
    md += f"**Readability Score:** {result.get('readability_score', 'N/A')}/100\n"
    md += f"**Architecture Score:** {result.get('architecture_score', 'N/A')}/100\n\n"
    
    md += "## Vulnerabilities\n"
    for v in result.get('vulnerabilities', []):
        md += f"- {v}\n"
    if not result.get('vulnerabilities'): md += "No vulnerabilities found.\n"
    
    md += "\n## Performance Issues\n"
    for p in result.get('performance_issues', []):
        md += f"- {p}\n"
    if not result.get('performance_issues'): md += "No performance issues found.\n"
        
    md += "\n## Suggested Improvements\n"
    for s in result.get('suggested_improvements', []):
        md += f"- {s}\n"
        
    return md
