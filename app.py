import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from sales_analyzer import SalesAnalyzer
from ai_insights import AIAnalyst
import os
from datetime import datetime, timedelta

# Page Configuration
st.set_page_config(
    page_title="AI-Powered Sales Report Generator",
    page_icon="👓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- DARK THEME ---
theme = {
    'bg': '#0a0e1a', 'sidebar_bg': '#111827', 'card': '#1f2937',
    'card_hover': '#374151', 'card_border': '#374151',
    'text': '#f9fafb', 'text_secondary': '#9ca3af',
    'accent': '#06b6d4', 'success': '#10b981', 'warning': '#f59e0b', 'danger': '#ef4444',
}

# --- CSS ---
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
* {{ font-family: 'Inter', sans-serif; }}
.stApp {{ background: linear-gradient(135deg, #0a0e1a 0%, #111827 100%); }}

/* Header */
.header-bar {{
    background: rgba(17, 24, 39, 0.9);
    backdrop-filter: blur(12px);
    border-bottom: 1px solid {theme['card_border']};
    padding: 1rem 2rem;
    margin: -1rem -1rem 2rem -1rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
}}
.header-title {{
    font-size: 1.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, {theme['accent']}, #8b5cf6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}}
.ai-status {{
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    background: rgba(6, 182, 212, 0.1);
    border: 1px solid rgba(6, 182, 212, 0.3);
    border-radius: 50px;
    padding: 0.5rem 1rem;
    font-size: 0.75rem;
    font-weight: 600;
    color: {theme['accent']};
}}
.ai-pulse {{
    width: 8px; height: 8px;
    background: {theme['success']};
    border-radius: 50%;
    animation: pulse 2s infinite;
}}
@keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.5; }} }}

/* Sidebar */
section[data-testid="stSidebar"] {{ background: {theme['sidebar_bg']}; border-right: 1px solid {theme['card_border']}; }}
.logo-container {{
    text-align: center;
    padding: 2rem 1rem;
    border-bottom: 1px solid {theme['card_border']};
    margin-bottom: 1rem;
}}
.logo-icon {{
    width: 50px; height: 50px;
    margin: 0 auto 1rem;
    background: linear-gradient(135deg, {theme['accent']}, #8b5cf6);
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.5rem;
}}
.logo-text {{ font-size: 1.25rem; font-weight: 800; color: {theme['text']}; letter-spacing: 0.2em; }}
.logo-subtext {{ font-size: 0.7rem; color: {theme['accent']}; text-transform: uppercase; letter-spacing: 0.3em; margin-top: 0.5rem; }}

.stRadio > div > label {{
    color: {theme['text_secondary']} !important;
    padding: 0.875rem 1rem !important;
    border-radius: 10px !important;
    margin: 0.25rem 0 !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
    border: 1px solid transparent;
}}
.stRadio > div > label:hover {{ background: {theme['card']} !important; color: {theme['text']} !important; border-color: {theme['card_border']}; transform: translateX(4px); }}
.stRadio > div > label[data-baseweb="radio"] {{ background: {theme['card']} !important; color: {theme['accent']} !important; border-color: {theme['accent']}; box-shadow: 0 0 20px rgba(6, 182, 212, 0.1); }}

/* Cards */
.content-card {{
    background: {theme['card']};
    border: 1px solid {theme['card_border']};
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    transition: all 0.3s ease;
}}
.content-card:hover {{ border-color: {theme['accent']}40; box-shadow: 0 10px 30px -10px rgba(0,0,0,0.5); }}
.card-header {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; }}
.card-title {{ font-size: 1.125rem; font-weight: 700; color: {theme['text']}; }}

/* KPI */
.kpi-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; margin-bottom: 1.5rem; }}
.kpi-card {{
    background: linear-gradient(145deg, {theme['card']} 0%, rgba(31,41,55,0.8) 100%);
    border: 1px solid {theme['card_border']};
    border-radius: 16px;
    padding: 1.25rem;
    transition: all 0.3s ease;
}}
.kpi-card:hover {{ transform: translateY(-3px); border-color: var(--accent); box-shadow: 0 10px 25px -5px var(--shadow); }}
.kpi-card.cyan {{ --accent: #06b6d4; --shadow: rgba(6,182,212,0.2); }}
.kpi-card.emerald {{ --accent: #10b981; --shadow: rgba(16,185,129,0.2); }}
.kpi-card.amber {{ --accent: #f59e0b; --shadow: rgba(245,158,11,0.2); }}
.kpi-card.violet {{ --accent: #8b5cf6; --shadow: rgba(139,92,246,0.2); }}
.kpi-card.red {{ --accent: #ef4444; --shadow: rgba(239,68,68,0.2); }}

.kpi-icon-box {{
    width: 48px; height: 48px;
    border-radius: 12px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.5rem; margin-bottom: 0.75rem;
    background: linear-gradient(135deg, var(--accent)20, var(--accent)40);
    border: 1px solid var(--accent)30;
}}
.kpi-label {{ color: {theme['text_secondary']}; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; }}
.kpi-value {{ color: {theme['text']}; font-size: 1.75rem; font-weight: 700; margin: 0.5rem 0; }}
.kpi-change {{ font-size: 0.875rem; font-weight: 600; }}
.kpi-change.up {{ color: {theme['success']}; }}
.kpi-change.down {{ color: {theme['danger']}; }}

/* Tables */
.stDataFrame {{ border: 1px solid {theme['card_border']}; border-radius: 12px; overflow: hidden; }}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {{
    gap: 0.5rem;
    background: {theme['card']};
    border-radius: 12px;
    padding: 0.5rem;
    border: 1px solid {theme['card_border']};
}}
.stTabs [data-baseweb="tab"] {{
    border-radius: 8px;
    padding: 0.75rem 1.5rem;
    font-weight: 500;
    color: {theme['text_secondary']};
}}
.stTabs [aria-selected="true"] {{
    background: {theme['accent']} !important;
    color: white !important;
}}

/* Buttons */
.stButton > button {{
    background: linear-gradient(135deg, {theme['accent']}, #0891b2) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.75rem 1.5rem !important;
    font-weight: 600 !important;
    transition: all 0.3s !important;
}}
.stButton > button:hover {{
    transform: translateY(-2px);
    box-shadow: 0 10px 20px -5px rgba(6,182,212,0.4);
}}

/* Insights */
.insight-item {{
    background: {theme['bg']};
    border: 1px solid {theme['card_border']};
    border-radius: 12px;
    padding: 1rem;
    margin-bottom: 0.75rem;
    border-left: 3px solid var(--color);
    transition: all 0.3s;
}}
.insight-item:hover {{ transform: translateX(5px); background: {theme['card']}; }}
.insight-tag {{ font-size: 0.75rem; font-weight: 700; text-transform: uppercase; color: var(--color); margin-bottom: 0.25rem; }}
.insight-text {{ color: {theme['text_secondary']}; font-size: 0.875rem; }}

/* Responsive */
@media (max-width: 1200px) {{ .kpi-grid {{ grid-template-columns: repeat(2, 1fr); }} }}
@media (max-width: 768px) {{ .kpi-grid {{ grid-template-columns: 1fr; }} }}
</style>
""", unsafe_allow_html=True)

# --- Load Data ---
@st.cache_data
def load_data():
    if not os.path.exists('data/sales_data.csv'):
        return None
    analyzer = SalesAnalyzer('data/sales_data.csv')
    if not analyzer.load_data():
        return None
    analyzer.clean_data()
    analyzer.calculate_metrics()
    return analyzer

analyzer = load_data()

if analyzer is None:
    st.error("⚠️ Data file not found! Please run `data_generator.py` first.")
    st.stop()

# Get date range
date_min = analyzer.df['Date'].min()
date_max = analyzer.df['Date'].max()
date_range_str = f"{date_min.strftime('%d %b')} - {date_max.strftime('%d %b, %Y')}"

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("""
    <div class="logo-container">
        <div class="logo-icon">◆</div>
        <div class="logo-text">LENSKART</div>
        <div class="logo-subtext">Intelligence</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Navigation")
    page = st.radio("", ["📊 Dashboard", "📈 Analytics", "🏪 Stores", "👓 Products", "🤖 AI Insights", "📑 Reports"], label_visibility="collapsed")

    st.markdown("---")
    st.markdown("### Filters")
    store_list = ['All Stores'] + sorted(list(analyzer.df['Store_ID'].unique()))
    selected_store = st.selectbox("Select Store", store_list, label_visibility="collapsed")

# Apply filter
if selected_store != 'All Stores':
    filtered_df = analyzer.df[analyzer.df['Store_ID'] == selected_store].copy()
else:
    filtered_df = analyzer.df.copy()

analyzer.df = filtered_df
analyzer.calculate_metrics()
metrics = analyzer.get_kpis()
store_perf = analyzer.get_store_performance()

# --- HEADER ---
st.markdown(f"""
<div class="header-bar">
    <div>
        <div class="header-title">AI-Powered Sales Report Generator</div>
        <div style="color: {theme['text_secondary']}; font-size: 0.875rem;">Real-time operational intelligence</div>
    </div>
    <div class="ai-status">
        <div class="ai-pulse"></div>
        <span>AI Active</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ==========================
# DASHBOARD PAGE
# ==========================
if "Dashboard" in page:
    col1, col2 = st.columns([3, 1])
    with col1:
        st.title("Store Performance Overview")
    with col2:
        st.markdown(f"<div style='text-align: right; margin-top: 1rem; color: {theme['text_secondary']};'>📅 {date_range_str}</div>", unsafe_allow_html=True)

    # KPIs
    cols = st.columns(4)
    kpis = [
        ("Total Revenue", f"₹{metrics.get('Total Revenue', 0)/1000000:.1f}M", "+12.5%", "cyan", "💰", True),
        ("Total Orders", f"{metrics.get('Total Orders', 0):,}", "+8.2%", "emerald", "🛒", True),
        ("Conversion Rate", f"{metrics.get('Avg Conversion', 0):.1f}%", "+2.1%", "amber", "📊", True),
        ("Avg Order Value", f"₹{metrics.get('Avg AOV', 0):,.0f}", "+5.4%", "violet", "🎯", True)
    ]
    for col, (label, value, change, color, icon, is_up) in zip(cols, kpis):
        with col:
            change_class = "up" if is_up else "down"
            arrow = "↑" if is_up else "↓"
            st.markdown(f"""
            <div class="kpi-card {color}">
                <div class="kpi-icon-box">{icon}</div>
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{value}</div>
                <div class="kpi-change {change_class}">{arrow} {change}</div>
            </div>
            """, unsafe_allow_html=True)

    # Main Content
    left, right = st.columns([1, 1])

    with left:
        # AI Insights
        st.markdown("""
        <div class="content-card">
            <div class="card-header"><div class="card-title">🤖 AI Analyst Insights</div></div>
        """, unsafe_allow_html=True)

        ai = AIAnalyst(analyzer.df, analyzer.daily_metrics)
        insights = ai.generate_insights()[:3]

        for insight in insights:
            if "Alert" in insight or "🔴" in insight:
                color, tag = theme['danger'], "Critical"
            elif "Anomaly" in insight or "⚠️" in insight:
                color, tag = theme['warning'], "Warning"
            elif "Trend" in insight or "✅" in insight:
                color, tag = theme['success'], "Trend"
            else:
                color, tag = theme['accent'], "Insight"

            clean_text = insight.replace("🔴", "").replace("⚠️", "").replace("✅", "").replace("📈", "").replace(f"**{tag}:**", "").strip()

            st.markdown(f"""
            <div class="insight-item" style="--color: {color}">
                <div class="insight-tag">{tag}</div>
                <div class="insight-text">{clean_text}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        # Category Mix
        st.markdown("""
        <div class="content-card">
            <div class="card-header"><div class="card-title">🥧 Category Mix</div></div>
        """, unsafe_allow_html=True)

        cat_data = analyzer.df.groupby('Category')['Revenue'].sum().reset_index()
        fig = go.Figure(data=[go.Pie(
            labels=cat_data['Category'], values=cat_data['Revenue'], hole=0.7,
            marker=dict(colors=['#06b6d4', '#8b5cf6', '#10b981', '#f59e0b'], line=dict(color='#1f2937', width=2)),
            textinfo='none', hovertemplate='<b>%{label}</b><br>₹%{value:,.0f}<extra></extra>'
        )])
        fig.update_layout(
            height=280, margin=dict(l=20, r=20, t=20, b=20),
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
            showlegend=True, legend=dict(orientation="v", yanchor="middle", y=0.5, xanchor="left", x=0.8, font=dict(color='#9ca3af', size=11)),
            annotations=[dict(text='<b>Revenue<br>Mix</b>', x=0.5, y=0.5, font_size=12, font_color='#f9fafb', showarrow=False)]
        )
        st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        # Revenue Trend
        st.markdown("""
        <div class="content-card">
            <div class="card-header"><div class="card-title">📈 Revenue Trend</div></div>
        """, unsafe_allow_html=True)

        trend_data = analyzer.df.groupby('Date')['Revenue'].sum().reset_index()
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=trend_data['Date'], y=trend_data['Revenue'],
            mode='lines', fill='tozeroy', line=dict(color='#06b6d4', width=3),
            fillcolor='rgba(6, 182, 212, 0.1)', hovertemplate='₹%{y:,.0f}<extra></extra>'
        ))
        fig.update_layout(
            height=300, margin=dict(l=0, r=0, t=10, b=0),
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(showgrid=False, tickfont=dict(color='#6b7280', size=10), tickformat='%d %b'),
            yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', tickfont=dict(color='#6b7280', size=10), tickprefix='₹'),
            hovermode='x unified', showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
        st.markdown("</div>", unsafe_allow_html=True)

        # Store Leaderboard
        st.markdown("""
        <div class="content-card">
            <div class="card-header"><div class="card-title">🏆 Store Leaderboard</div></div>
        """, unsafe_allow_html=True)

        top_stores = store_perf.head(4)
        max_rev = top_stores['Revenue'].max()

        for idx, (_, row) in enumerate(top_stores.iterrows()):
            bar_width = (row['Revenue'] / max_rev) * 100
            trend = ['▲', '▲', '▶', '▼'][idx]
            trend_color = ['#10b981', '#10b981', '#9ca3af', '#ef4444'][idx]

            st.markdown(f"""
            <div style="display: grid; grid-template-columns: 40px 2fr 1.5fr 1fr 50px; align-items: center; padding: 0.75rem; border-bottom: 1px solid {theme['card_border']}; border-radius: 8px; transition: all 0.2s;" onmouseover="this.style.background='{theme['bg']}'" onmouseout="this.style.background='transparent'">
                <div style="width: 32px; height: 32px; border-radius: 8px; background: {'linear-gradient(135deg, #fbbf24, #f59e0b)' if idx==0 else 'linear-gradient(135deg, #9ca3af, #6b7280)' if idx==1 else 'linear-gradient(135deg, #cd7f32, #b45309)' if idx==2 else theme['bg']}; color: {'#000' if idx<2 else '#fff' if idx==2 else theme['text_secondary']}; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 0.875rem;">{idx+1}</div>
                <div style="color: {theme['text']}; font-weight: 600;">{row['Store_ID']}</div>
                <div>
                    <div style="color: {theme['text']}; font-size: 0.875rem; margin-bottom: 0.25rem;">₹{row['Revenue']/1000:.0f}k</div>
                    <div style="height: 6px; background: {theme['bg']}; border-radius: 3px;">
                        <div style="height: 100%; width: {bar_width}%; background: linear-gradient(90deg, #06b6d4, #8b5cf6); border-radius: 3px;"></div>
                    </div>
                </div>
                <div style="color: {theme['text_secondary']};">{row['Conversion_Rate']:.1f}%</div>
                <div style="text-align: center; color: {trend_color}; font-size: 1.25rem;">{trend}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

    # Quick Actions
    st.markdown("""
    <div class="content-card">
        <div class="card-header"><div class="card-title">⚡ Quick Actions</div></div>
        <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem;">
    """, unsafe_allow_html=True)

    act_cols = st.columns(4)
    actions = [("📄", "Generate Report"), ("📤", "Export Data"), ("🔔", "Schedule Alert"), ("🔮", "AI Forecast")]
    for col, (icon, label) in zip(act_cols, actions):
        with col:
            st.markdown(f"""
            <div style="background: {theme['card']}; border: 1px solid {theme['card_border']}; border-radius: 12px; padding: 1.25rem; text-align: center; cursor: pointer; transition: all 0.3s;" onmouseover="this.style.borderColor='{theme['accent']}'; this.style.transform='translateY(-3px)'" onmouseout="this.style.borderColor='{theme['card_border']}'; this.style.transform='translateY(0)'">
                <div style="font-size: 1.5rem; margin-bottom: 0.5rem;">{icon}</div>
                <div style="color: {theme['text_secondary']}; font-size: 0.875rem; font-weight: 500;">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("</div></div>", unsafe_allow_html=True)

# ==========================
# ANALYTICS PAGE
# ==========================
elif "Analytics" in page:
    st.title("📈 Advanced Analytics")
    st.markdown(f"<p style='color: {theme['text_secondary']}; margin-bottom: 2rem;'>Deep dive into sales performance metrics and trends</p>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📊 Performance Trends", "🎯 Conversion Analysis", "💰 Revenue Breakdown"])

    with tab1:
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown(f"""
            <div class="content-card">
                <div class="card-header"><div class="card-title">Daily Revenue Trend</div></div>
            """, unsafe_allow_html=True)

            daily_rev = analyzer.df.groupby('Date')['Revenue'].sum().reset_index()
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=daily_rev['Date'], y=daily_rev['Revenue'], mode='lines+markers',
                line=dict(color='#06b6d4', width=3), marker=dict(size=6, color='#06b6d4'),
                fill='tozeroy', fillcolor='rgba(6,182,212,0.1)'))
            fig.update_layout(height=400, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                xaxis=dict(showgrid=False, tickfont=dict(color='#6b7280')),
                yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', tickfont=dict(color='#6b7280'), tickprefix='₹'),
                margin=dict(l=0, r=0, t=0, b=0))
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="content-card">
                <div class="card-header"><div class="card-title">Weekly Performance</div></div>
            """, unsafe_allow_html=True)

            analyzer.df['Week'] = analyzer.df['Date'].dt.isocalendar().week
            weekly = analyzer.df.groupby('Week')['Revenue'].sum().reset_index().tail(8)

            fig = go.Figure(go.Bar(x=weekly['Week'], y=weekly['Revenue'], marker_color='#8b5cf6'))
            fig.update_layout(height=400, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                xaxis=dict(showgrid=False, tickfont=dict(color='#6b7280'), title='Week #'),
                yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', tickfont=dict(color='#6b7280'), tickprefix='₹'),
                margin=dict(l=0, r=0, t=0, b=0))
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

    with tab2:
        col1, col2 = st.columns([1, 1])
        with col1:
            st.markdown(f"""
            <div class="content-card">
                <div class="card-header"><div class="card-title">Conversion Rate by Store</div></div>
            """, unsafe_allow_html=True)

            conv_data = store_perf.sort_values('Conversion_Rate', ascending=True).tail(8)
            fig = go.Figure(go.Bar(
                x=conv_data['Conversion_Rate'],
                y=conv_data['Store_ID'],
                orientation='h',
                marker=dict(color=conv_data['Conversion_Rate'], colorscale=['#ef4444', '#f59e0b', '#10b981'], showscale=False)
            ))
            fig.update_layout(height=400, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', tickfont=dict(color='#6b7280'), title='Conversion %'),
                yaxis=dict(showgrid=False, tickfont=dict(color='#6b7280')),
                margin=dict(l=0, r=0, t=0, b=0))
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="content-card">
                <div class="card-header"><div class="card-title">Footfall vs Conversion</div></div>
            """, unsafe_allow_html=True)

            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=store_perf['Footfall'], y=store_perf['Conversion_Rate'],
                mode='markers+text', text=store_perf['Store_ID'], textposition="top center",
                marker=dict(size=store_perf['Revenue']/5000, color=store_perf['Conversion_Rate'],
                colorscale=['#ef4444', '#f59e0b', '#10b981'], showscale=True, colorbar=dict(title="Conv %")),
                textfont=dict(color='#9ca3af', size=9)
            ))
            fig.update_layout(height=400, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', tickfont=dict(color='#6b7280'), title='Footfall'),
                yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', tickfont=dict(color='#6b7280'), title='Conversion %'),
                margin=dict(l=0, r=0, t=0, b=0))
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

    with tab3:
        col1, col2 = st.columns([1, 1])
        with col1:
            st.markdown(f"""
            <div class="content-card">
                <div class="card-header"><div class="card-title">Revenue by Category</div></div>
            """, unsafe_allow_html=True)

            cat_rev = analyzer.df.groupby('Category')['Revenue'].sum().reset_index().sort_values('Revenue', ascending=True)
            fig = go.Figure(go.Bar(
                x=cat_rev['Revenue'], y=cat_rev['Category'], orientation='h',
                marker=dict(color=['#f59e0b', '#10b981', '#8b5cf6', '#06b6d4'])
            ))
            fig.update_layout(height=350, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', tickfont=dict(color='#6b7280'), tickprefix='₹'),
                yaxis=dict(showgrid=False, tickfont=dict(color='#6b7280')),
                margin=dict(l=0, r=0, t=0, b=0))
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="content-card">
                <div class="card-header"><div class="card-title">Average Order Value Trend</div></div>
            """, unsafe_allow_html=True)

            daily_aov = analyzer.daily_metrics.groupby('Date')['AOV'].mean().reset_index()
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=daily_aov['Date'], y=daily_aov['AOV'], mode='lines',
                line=dict(color='#f59e0b', width=3), fill='tozeroy', fillcolor='rgba(245,158,11,0.1)'))
            fig.update_layout(height=350, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                xaxis=dict(showgrid=False, tickfont=dict(color='#6b7280')),
                yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', tickfont=dict(color='#6b7280'), tickprefix='₹'),
                margin=dict(l=0, r=0, t=0, b=0))
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

# ==========================
# STORES PAGE
# ==========================
elif "Stores" in page:
    st.title("🏪 Store Management")
    st.markdown(f"<p style='color: {theme['text_secondary']}; margin-bottom: 2rem;'>Monitor and manage individual store performance</p>", unsafe_allow_html=True)

    # Store selector
    all_stores = sorted(analyzer.df['Store_ID'].unique())
    selected_store_detail = st.selectbox("Select a store to view details", all_stores)

    store_data = analyzer.df[analyzer.df['Store_ID'] == selected_store_detail]
    store_daily = analyzer.daily_metrics[analyzer.daily_metrics['Store_ID'] == selected_store_detail]

    # Store KPIs
    cols = st.columns(4)
    store_metrics = {
        'Total Revenue': store_data['Revenue'].sum(),
        'Total Orders': store_data['Units_Sold'].sum(),
        'Avg Conversion': store_daily['Conversion_Rate'].mean(),
        'Avg AOV': store_data['Revenue'].sum() / store_data['Units_Sold'].sum() if store_data['Units_Sold'].sum() > 0 else 0
    }

    for col, (label, value) in zip(cols, store_metrics.items()):
        with col:
            formatted = f"₹{value/1000:.0f}k" if 'Revenue' in label else f"{value:,.0f}" if 'Orders' in label else f"{value:.1f}%" if 'Conv' in label else f"₹{value:.0f}"
            st.markdown(f"""
            <div class="content-card" style="text-align: center;">
                <div style="color: {theme['text_secondary']}; font-size: 0.875rem; margin-bottom: 0.5rem;">{label}</div>
                <div style="color: {theme['text']}; font-size: 1.75rem; font-weight: 700;">{formatted}</div>
            </div>
            """, unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown(f"""
        <div class="content-card">
            <div class="card-header"><div class="card-title">Store Revenue Trend</div></div>
        """, unsafe_allow_html=True)

        store_trend = store_data.groupby('Date')['Revenue'].sum().reset_index()
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=store_trend['Date'], y=store_trend['Revenue'], mode='lines+markers',
            line=dict(color='#06b6d4', width=3), marker=dict(size=8), fill='tozeroy', fillcolor='rgba(6,182,212,0.1)'))
        fig.update_layout(height=350, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(showgrid=False, tickfont=dict(color='#6b7280')),
            yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', tickfont=dict(color='#6b7280'), tickprefix='₹'),
            margin=dict(l=0, r=0, t=0, b=0))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="content-card">
            <div class="card-header"><div class="card-title">Category Breakdown</div></div>
        """, unsafe_allow_html=True)

        store_cat = store_data.groupby('Category')['Revenue'].sum().reset_index()
        fig = go.Figure(data=[go.Pie(labels=store_cat['Category'], values=store_cat['Revenue'], hole=0.6,
            marker=dict(colors=['#06b6d4', '#8b5cf6', '#10b981', '#f59e0b'], line=dict(color='#1f2937', width=2)),
            textinfo='label+percent', textfont=dict(size=10, color='#f9fafb'))])
        fig.update_layout(height=350, paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=0, b=0), showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # Store comparison table
    st.markdown(f"""
    <div class="content-card">
        <div class="card-header"><div class="card-title">📋 All Stores Comparison</div></div>
    """, unsafe_allow_html=True)

    comparison_df = store_perf.copy()
    comparison_df['Revenue'] = comparison_df['Revenue'].apply(lambda x: f"₹{x:,.0f}")
    comparison_df['Conversion_Rate'] = comparison_df['Conversion_Rate'].apply(lambda x: f"{x:.1f}%")
    comparison_df['AOV'] = comparison_df['AOV'].apply(lambda x: f"₹{x:.0f}")
    comparison_df['Units_Sold'] = comparison_df['Units_Sold'].apply(lambda x: f"{x:,}")

    st.dataframe(comparison_df, use_container_width=True, hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ==========================
# PRODUCTS PAGE
# ==========================
elif "Products" in page:
    st.title("👓 Product Analytics")
    st.markdown(f"<p style='color: {theme['text_secondary']}; margin-bottom: 2rem;'>Analyze product performance across categories</p>", unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["📊 Category Analysis", "🏆 Top Products"])

    with tab1:
        col1, col2 = st.columns([1, 1])
        with col1:
            st.markdown(f"""
            <div class="content-card">
                <div class="card-header"><div class="card-title">Revenue by Category</div></div>
            """, unsafe_allow_html=True)

            cat_stats = analyzer.df.groupby('Category').agg({
                'Revenue': 'sum',
                'Units_Sold': 'sum'
            }).reset_index().sort_values('Revenue', ascending=False)

            fig = go.Figure(go.Bar(
                x=cat_stats['Category'], y=cat_stats['Revenue'],
                marker=dict(color=['#06b6d4', '#8b5cf6', '#10b981', '#f59e0b'])
            ))
            fig.update_layout(height=350, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                xaxis=dict(showgrid=False, tickfont=dict(color='#6b7280')),
                yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', tickfont=dict(color='#6b7280'), tickprefix='₹'),
                margin=dict(l=0, r=0, t=0, b=0))
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="content-card">
                <div class="card-header"><div class="card-title">Units Sold by Category</div></div>
            """, unsafe_allow_html=True)

            fig = go.Figure(go.Bar(
                x=cat_stats['Category'], y=cat_stats['Units_Sold'],
                marker=dict(color=['#10b981', '#f59e0b', '#8b5cf6', '#06b6d4'])
            ))
            fig.update_layout(height=350, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                xaxis=dict(showgrid=False, tickfont=dict(color='#6b7280')),
                yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.03)', tickfont=dict(color='#6b7280')),
                margin=dict(l=0, r=0, t=0, b=0))
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

        # Category metrics
        st.markdown(f"""
        <div class="content-card">
            <div class="card-header"><div class="card-title">Category Performance Metrics</div></div>
        """, unsafe_allow_html=True)

        metrics_cols = st.columns(4)
        for col, (_, row) in zip(metrics_cols, cat_stats.iterrows()):
            with col:
                st.markdown(f"""
                <div style="background: {theme['bg']}; border-radius: 12px; padding: 1.25rem; text-align: center; border: 1px solid {theme['card_border']};">
                    <div style="color: {theme['accent']}; font-size: 1.5rem; margin-bottom: 0.5rem;">{row['Category'][:3].upper()}</div>
                    <div style="color: {theme['text']}; font-size: 1.25rem; font-weight: 700;">₹{row['Revenue']/1000:.0f}k</div>
                    <div style="color: {theme['text_secondary']}; font-size: 0.875rem;">{row['Units_Sold']:,} units</div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

    with tab2:
        st.markdown(f"""
        <div class="content-card">
            <div class="card-header"><div class="card-title">Top Performing Product Categories by Store</div></div>
        """, unsafe_allow_html=True)

        top_products = analyzer.df.groupby(['Store_ID', 'Category'])['Revenue'].sum().reset_index()
        top_products = top_products.sort_values('Revenue', ascending=False).head(20)

        fig = px.treemap(top_products, path=['Category', 'Store_ID'], values='Revenue',
                         color='Revenue', color_continuous_scale=['#06b6d4', '#8b5cf6', '#f59e0b'])
        fig.update_layout(height=500, paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=0, b=0))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ==========================
# AI INSIGHTS PAGE
# ==========================
elif "AI Insights" in page:
    st.title("🤖 AI-Powered Insights")
    st.markdown(f"<p style='color: {theme['text_secondary']}; margin-bottom: 2rem;'>Automated anomaly detection and intelligent recommendations</p>", unsafe_allow_html=True)

    # Generate all insights
    ai = AIAnalyst(analyzer.df, analyzer.daily_metrics)
    all_insights = ai.generate_insights()

    # Categorize insights
    critical = [i for i in all_insights if "Alert" in i or "🔴" in i]
    warnings = [i for i in all_insights if "Anomaly" in i or "⚠️" in i]
    trends = [i for i in all_insights if "Trend" in i or "✅" in i or "📈" in i]

    # Stats
    cols = st.columns(4)
    stats = [("Critical Alerts", len(critical), theme['danger'], "🚨"),
             ("Warnings", len(warnings), theme['warning'], "⚠️"),
             ("Trends", len(trends), theme['success'], "📈"),
             ("Total Insights", len(all_insights), theme['accent'], "💡")]

    for col, (label, count, color, icon) in zip(cols, stats):
        with col:
            st.markdown(f"""
            <div class="content-card" style="border-left: 4px solid {color}; text-align: center;">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">{icon}</div>
                <div style="color: {theme['text']}; font-size: 2rem; font-weight: 700;">{count}</div>
                <div style="color: {theme['text_secondary']}; font-size: 0.875rem;">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    # Insights feed
    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown(f"""
        <div class="content-card">
            <div class="card-header">
                <div class="card-title">🚨 Critical Alerts</div>
                <div style="background: {theme['danger']}20; color: {theme['danger']}; padding: 0.25rem 0.75rem; border-radius: 50px; font-size: 0.75rem; font-weight: 600;">{len(critical)} Active</div>
            </div>
        """, unsafe_allow_html=True)

        if critical:
            for insight in critical[:3]:
                clean = insight.replace("🔴", "").replace("**Alert:**", "").strip()
                st.markdown(f"""
                <div class="insight-item" style="--color: {theme['danger']}; margin-bottom: 0.75rem;">
                    <div class="insight-tag">Critical</div>
                    <div class="insight-text">{clean}</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown(f"<div style='color: {theme['text_secondary']}; text-align: center; padding: 2rem;'>✅ No critical alerts detected</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="content-card">
            <div class="card-header">
                <div class="card-title">⚠️ Anomalies Detected</div>
                <div style="background: {theme['warning']}20; color: {theme['warning']}; padding: 0.25rem 0.75rem; border-radius: 50px; font-size: 0.75rem; font-weight: 600;">{len(warnings)} Found</div>
            </div>
        """, unsafe_allow_html=True)

        if warnings:
            for insight in warnings[:3]:
                clean = insight.replace("⚠️", "").replace("**Anomaly Detected:**", "").strip()
                st.markdown(f"""
                <div class="insight-item" style="--color: {theme['warning']}; margin-bottom: 0.75rem;">
                    <div class="insight-tag">Warning</div>
                    <div class="insight-text">{clean}</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown(f"<div style='color: {theme['text_secondary']}; text-align: center; padding: 2rem;'>✅ No anomalies detected</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

    # Trends
    st.markdown(f"""
    <div class="content-card">
        <div class="card-header">
            <div class="card-title">📈 Positive Trends & Insights</div>
            <div style="background: {theme['success']}20; color: {theme['success']}; padding: 0.25rem 0.75rem; border-radius: 50px; font-size: 0.75rem; font-weight: 600;">{len(trends)} Insights</div>
        </div>
        <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 1rem;">
    """, unsafe_allow_html=True)

    for insight in trends[:4]:
        clean = insight.replace("✅", "").replace("📈", "").replace("**Trend:**", "").replace("**Insight:**", "").strip()
        st.markdown(f"""
        <div class="insight-item" style="--color: {theme['success']};">
            <div class="insight-tag">Trend</div>
            <div class="insight-text">{clean}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div></div>", unsafe_allow_html=True)

    # AI Recommendations
    st.markdown(f"""
    <div class="content-card">
        <div class="card-header"><div class="card-title">🎯 AI Recommendations</div></div>
        <div style="background: linear-gradient(135deg, {theme['accent']}10, {theme['accent']}05); border: 1px solid {theme['accent']}30; border-radius: 12px; padding: 1.5rem;">
            <h4 style="color: {theme['accent']}; margin-bottom: 1rem;">Based on current data analysis:</h4>
            <ul style="color: {theme['text_secondary']}; line-height: 2;">
                <li>Focus marketing efforts on <strong style="color: {theme['text']}">Eyeglasses</strong> category showing 23% growth</li>
                <li>Investigate staffing at <strong style="color: {theme['text']}">LENS-MUM-001</strong> due to low conversion</li>
                <li>Increase inventory for weekends (15% higher conversion)</li>
                <li>Optimize pricing for Sunglasses during peak hours</li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ==========================
# REPORTS PAGE
# ==========================
elif "Reports" in page:
    st.title("📑 Reports & Exports")
    st.markdown(f"<p style='color: {theme['text_secondary']}; margin-bottom: 2rem;'>Generate and download detailed reports</p>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📊 Generate Report", "📥 Downloads", "📅 Scheduled Reports"])

    with tab1:
        col1, col2 = st.columns([1, 1])
        with col1:
            st.markdown(f"""
            <div class="content-card">
                <div class="card-header"><div class="card-title">Report Configuration</div></div>
            """, unsafe_allow_html=True)

            report_type = st.selectbox("Report Type", ["Sales Summary", "Store Performance", "Product Analysis", "AI Insights Report"])
            date_range = st.date_input("Date Range", [date_min, date_max])
            format_type = st.selectbox("Format", ["PDF", "Excel", "CSV"])

            if st.button("🚀 Generate Report", type="primary"):
                with st.spinner("Generating report..."):
                    import time
                    time.sleep(2)
                    st.success(f"✅ {report_type} generated successfully!")
                    st.download_button("⬇️ Download Report", b"Report data here", f"report.{format_type.lower()}")

            st.markdown("</div>", unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="content-card">
                <div class="card-header"><div class="card-title">Report Preview</div></div>
                <div style="background: {theme['bg']}; border-radius: 12px; padding: 2rem; text-align: center; border: 2px dashed {theme['card_border']};">
                    <div style="font-size: 3rem; margin-bottom: 1rem;">📄</div>
                    <div style="color: {theme['text_secondary']}; margin-bottom: 1rem;">Select parameters and generate a report</div>
                    <div style="color: {theme['accent']}; font-size: 0.875rem;">Supported formats: PDF, Excel, CSV</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with tab2:
        st.markdown(f"""
        <div class="content-card">
            <div class="card-header"><div class="card-title">Recent Downloads</div></div>
        """, unsafe_allow_html=True)

        downloads = [
            ("Sales_Summary_Feb2024.pdf", "2.4 MB", "Today, 10:30 AM"),
            ("Store_Performance_Week8.xlsx", "1.8 MB", "Yesterday, 4:15 PM"),
            ("Product_Analysis_Q1.csv", "856 KB", "Feb 12, 2024"),
            ("AI_Insights_Report.pdf", "3.1 MB", "Feb 10, 2024")
        ]

        for filename, size, date in downloads:
            st.markdown(f"""
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 1rem; background: {theme['bg']}; border-radius: 10px; margin-bottom: 0.75rem; border: 1px solid {theme['card_border']};">
                <div style="display: flex; align-items: center; gap: 1rem;">
                    <div style="font-size: 1.5rem;">📄</div>
                    <div>
                        <div style="color: {theme['text']}; font-weight: 600;">{filename}</div>
                        <div style="color: {theme['text_secondary']}; font-size: 0.875rem;">{size} • {date}</div>
                    </div>
                </div>
                <button style="background: {theme['accent']}; color: white; border: none; padding: 0.5rem 1rem; border-radius: 8px; cursor: pointer; font-weight: 500;">Download</button>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

    with tab3:
        st.markdown(f"""
        <div class="content-card">
            <div class="card-header"><div class="card-title">Scheduled Reports</div></div>
        """, unsafe_allow_html=True)

        schedules = [
            ("Daily Sales Summary", "Daily at 9:00 AM", "✅ Active", theme['success']),
            ("Weekly Performance", "Monday at 8:00 AM", "✅ Active", theme['success']),
            ("Monthly Deep Dive", "1st of month", "⏸️ Paused", theme['warning']),
            ("AI Anomaly Report", "Real-time", "✅ Active", theme['success'])
        ]

        for name, schedule, status, color in schedules:
            st.markdown(f"""
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 1.25rem; background: {theme['bg']}; border-radius: 12px; margin-bottom: 0.75rem; border: 1px solid {theme['card_border']};">
                <div>
                    <div style="color: {theme['text']}; font-weight: 600; margin-bottom: 0.25rem;">{name}</div>
                    <div style="color: {theme['text_secondary']}; font-size: 0.875rem;">🕐 {schedule}</div>
                </div>
                <div style="display: flex; align-items: center; gap: 1rem;">
                    <span style="color: {color}; font-weight: 600; font-size: 0.875rem;">{status}</span>
                    <button style="background: transparent; border: 1px solid {theme['card_border']}; color: {theme['text_secondary']}; padding: 0.5rem 1rem; border-radius: 8px; cursor: pointer;">Edit</button>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        if st.button("➕ Add New Schedule", type="primary"):
            st.info("Schedule creation form would open here")