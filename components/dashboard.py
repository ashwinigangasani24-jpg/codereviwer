import streamlit as st
import plotly.graph_objects as go
from utils.ui import render_metric_card

def render_dashboard(analysis_result):
    if not analysis_result:
        st.info("Run an analysis to view the dashboard.")
        return

    st.markdown("### 📊 AeroCode Insights Dashboard")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        score = analysis_result.get('readability_score', 0)
        render_metric_card("Readability", f"{score}/100")
        
    with col2:
        arch_score = analysis_result.get('architecture_score', 0)
        render_metric_card("Architecture", f"{arch_score}/100")
        
    with col3:
        time_comp = analysis_result.get('time_complexity', 'N/A')
        render_metric_card("Complexity", time_comp)
        
    with col4:
        risk = analysis_result.get('security_risk_level', 'Unknown')
        render_metric_card("Risk Level", risk)
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Plotly Radar Chart
    fig = go.Figure()
    
    categories = ['Readability', 'Architecture', 'Security', 'Performance', 'Maintainability']
    
    vuln_count = len(analysis_result.get('vulnerabilities', []))
    perf_count = len(analysis_result.get('performance_issues', []))
    
    sec_score = max(0, 100 - vuln_count * 20) if risk != "Critical" else 10
    perf_score = max(0, 100 - perf_count * 15)
    maint_score = min(100, (score + arch_score) // 2)
    
    values = [score, arch_score, sec_score, perf_score, maint_score]
    
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        fillcolor='rgba(0, 242, 254, 0.3)',
        line=dict(color='#00f2fe', width=3),
        name='AeroCode Quality'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                color='rgba(197, 198, 199, 0.5)',
                gridcolor='rgba(0, 242, 254, 0.1)'
            ),
            angularaxis=dict(
                color='rgba(197, 198, 199, 0.8)',
                gridcolor='rgba(0, 242, 254, 0.1)'
            ),
            bgcolor='rgba(0,0,0,0)'
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        showlegend=False,
        margin=dict(l=40, r=40, t=40, b=40),
        font=dict(family="Outfit", color="#c5c6c7")
    )
    
    st.plotly_chart(fig, use_container_width=True)
