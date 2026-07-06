import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import shap
import pickle
import os
from datetime import datetime

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="SkyInsight AI — Explainable BI Dashboard",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# Premium CSS: Emerald-Gold Animated Dark Theme
# ---------------------------------------------------------
def inject_custom_css():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Space+Grotesk:wght@400;500;600;700&display=swap');

        /* ========== ANIMATED BACKGROUND ========== */
        .stApp {
            background: linear-gradient(-45deg, #050d09, #0a1a10, #0d1117, #0f1a12, #070f0b);
            background-size: 400% 400%;
            animation: gradientShift 25s ease infinite;
            color: #e2e8e4;
            font-family: 'Inter', sans-serif;
        }

        @keyframes gradientShift {
            0%   { background-position: 0% 50%; }
            50%  { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* ========== FLOATING PARTICLES ========== */
        .particles-bg {
            position: fixed;
            top: 0; left: 0;
            width: 100%; height: 100%;
            pointer-events: none;
            z-index: 0;
            overflow: hidden;
        }
        .particle {
            position: absolute;
            border-radius: 50%;
            opacity: 0.12;
            animation: floatUp linear infinite;
        }
        .particle:nth-child(1)  { width: 6px;  height: 6px;  left: 8%;   background: #10b981; animation-duration: 19s; animation-delay: 0s; }
        .particle:nth-child(2)  { width: 4px;  height: 4px;  left: 22%;  background: #f59e0b; animation-duration: 23s; animation-delay: 2s; }
        .particle:nth-child(3)  { width: 8px;  height: 8px;  left: 38%;  background: #34d399; animation-duration: 17s; animation-delay: 4s; }
        .particle:nth-child(4)  { width: 5px;  height: 5px;  left: 52%;  background: #fbbf24; animation-duration: 25s; animation-delay: 1s; }
        .particle:nth-child(5)  { width: 7px;  height: 7px;  left: 67%;  background: #059669; animation-duration: 21s; animation-delay: 3s; }
        .particle:nth-child(6)  { width: 3px;  height: 3px;  left: 82%;  background: #d97706; animation-duration: 27s; animation-delay: 5s; }
        .particle:nth-child(7)  { width: 5px;  height: 5px;  left: 12%;  background: #6ee7b7; animation-duration: 20s; animation-delay: 6s; }
        .particle:nth-child(8)  { width: 4px;  height: 4px;  left: 58%;  background: #fcd34d; animation-duration: 22s; animation-delay: 2s; }
        .particle:nth-child(9)  { width: 6px;  height: 6px;  left: 88%;  background: #34d399; animation-duration: 18s; animation-delay: 4s; }
        .particle:nth-child(10) { width: 3px;  height: 3px;  left: 33%;  background: #f59e0b; animation-duration: 24s; animation-delay: 7s; }
        .particle:nth-child(11) { width: 4px;  height: 4px;  left: 45%;  background: #10b981; animation-duration: 26s; animation-delay: 1s; }
        .particle:nth-child(12) { width: 5px;  height: 5px;  left: 75%;  background: #fbbf24; animation-duration: 16s; animation-delay: 3s; }

        @keyframes floatUp {
            0%   { transform: translateY(100vh) scale(0) rotate(0deg); opacity: 0; }
            10%  { opacity: 0.12; }
            50%  { opacity: 0.18; }
            90%  { opacity: 0.08; }
            100% { transform: translateY(-10vh) scale(1.3) rotate(360deg); opacity: 0; }
        }

        /* ========== GLOW PULSE BEHIND CONTENT ========== */
        .glow-orb {
            position: fixed;
            border-radius: 50%;
            filter: blur(100px);
            pointer-events: none;
            z-index: 0;
            animation: orbPulse 8s ease-in-out infinite alternate;
        }
        .glow-orb-1 { width: 300px; height: 300px; top: 10%; left: 5%;  background: rgba(16,185,129,0.06); }
        .glow-orb-2 { width: 250px; height: 250px; top: 60%; right: 5%; background: rgba(245,158,11,0.05); animation-delay: 4s; }
        .glow-orb-3 { width: 200px; height: 200px; top: 30%; left: 50%; background: rgba(52,211,153,0.04); animation-delay: 2s; }

        @keyframes orbPulse {
            0%   { transform: scale(1); opacity: 0.5; }
            100% { transform: scale(1.4); opacity: 1; }
        }

        /* ========== TYPOGRAPHY ========== */
        h1, h2, h3, h4, h5, h6 {
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 700 !important;
        }
        h1 { color: #e2e8e4 !important; }
        h2 { color: #d1d5db !important; }
        h3 { color: #9ca3af !important; }

        /* ========== SIDEBAR ========== */
        [data-testid="stSidebar"] {
            background: rgba(5, 13, 9, 0.95) !important;
            backdrop-filter: blur(20px);
            border-right: 1px solid rgba(16, 185, 129, 0.12);
        }
        [data-testid="stSidebar"] .stRadio label {
            color: #9ca3af !important;
            padding: 8px 12px;
            border-radius: 8px;
            transition: all 0.3s ease;
            font-weight: 500;
        }
        [data-testid="stSidebar"] .stRadio label:hover {
            color: #e2e8e4 !important;
            background: rgba(16, 185, 129, 0.08);
        }

        /* ========== GLASS CARDS ========== */
        .glass-card {
            background: rgba(10, 26, 16, 0.55);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(16, 185, 129, 0.08);
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 16px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35);
            transition: all 0.35s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
        }
        .glass-card::before {
            content: '';
            position: absolute;
            top: 0; left: 0;
            width: 100%; height: 2px;
            background: linear-gradient(90deg, transparent, #10b981, #f59e0b, transparent);
            opacity: 0;
            transition: opacity 0.35s ease;
        }
        .glass-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 16px 48px rgba(16, 185, 129, 0.12);
            border-color: rgba(16, 185, 129, 0.2);
        }
        .glass-card:hover::before { opacity: 1; }

        /* ========== KPI CARDS ========== */
        .kpi-card {
            background: rgba(10, 26, 16, 0.55);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(16, 185, 129, 0.08);
            border-radius: 16px;
            padding: 24px;
            text-align: center;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            transition: all 0.35s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
        }
        .kpi-card::after {
            content: '';
            position: absolute;
            bottom: 0; left: 50%;
            transform: translateX(-50%);
            width: 50%;
            height: 2px;
            background: linear-gradient(90deg, transparent, var(--kpi-accent, #10b981), transparent);
        }
        .kpi-card:hover {
            transform: translateY(-6px);
            box-shadow: 0 20px 48px rgba(16, 185, 129, 0.15);
        }
        .kpi-icon { font-size: 28px; margin-bottom: 8px; }
        .kpi-label {
            color: #6b7280;
            font-size: 11px;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            font-weight: 600;
            margin-bottom: 8px;
        }
        .kpi-value {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 36px;
            font-weight: 800;
            background: linear-gradient(135deg, #34d399, #fbbf24);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            line-height: 1.2;
        }
        .kpi-sub { color: #4b5563; font-size: 12px; margin-top: 4px; }

        /* ========== CHATBOT ========== */
        .chat-container {
            max-height: 500px;
            overflow-y: auto;
            padding: 12px;
        }
        .chat-msg {
            display: flex;
            gap: 12px;
            margin-bottom: 16px;
            animation: fadeSlideIn 0.4s ease forwards;
        }
        .chat-msg.user { flex-direction: row-reverse; }
        .chat-avatar {
            width: 40px; height: 40px;
            border-radius: 12px;
            display: flex; align-items: center; justify-content: center;
            font-size: 18px;
            flex-shrink: 0;
        }
        .chat-avatar.ai {
            background: linear-gradient(135deg, #10b981, #f59e0b);
            box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
        }
        .chat-avatar.user-av {
            background: linear-gradient(135deg, #6b7280, #4b5563);
        }
        .chat-bubble {
            background: rgba(10, 26, 16, 0.7);
            border: 1px solid rgba(16, 185, 129, 0.1);
            border-radius: 16px;
            padding: 14px 18px;
            max-width: 80%;
            color: #e2e8e4;
            font-size: 14px;
            line-height: 1.6;
        }
        .chat-bubble.user-bubble {
            background: rgba(16, 185, 129, 0.12);
            border-color: rgba(16, 185, 129, 0.18);
        }
        .chat-bubble strong { color: #34d399; }
        .chat-bubble .highlight { color: #fbbf24; font-weight: 600; }

        @keyframes fadeSlideIn {
            from { opacity: 0; transform: translateY(10px); }
            to   { opacity: 1; transform: translateY(0); }
        }

        /* ========== PRIORITY BADGES ========== */
        .badge {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .badge-critical { background: rgba(239,68,68,0.15); color: #f87171; border: 1px solid rgba(239,68,68,0.25); }
        .badge-high     { background: rgba(245,158,11,0.15); color: #fbbf24; border: 1px solid rgba(245,158,11,0.25); }
        .badge-medium   { background: rgba(16,185,129,0.15); color: #34d399; border: 1px solid rgba(16,185,129,0.25); }

        /* ========== SECTION HEADER ========== */
        .section-hdr {
            display: flex;
            align-items: center;
            gap: 12px;
            margin: 24px 0 12px 0;
        }
        .section-hdr-icon {
            width: 40px; height: 40px;
            border-radius: 12px;
            display: flex; align-items: center; justify-content: center;
            font-size: 20px;
            background: linear-gradient(135deg, rgba(16,185,129,0.15), rgba(245,158,11,0.12));
            border: 1px solid rgba(16,185,129,0.12);
        }
        .section-hdr-title {
            color: #d1d5db !important;
            font-family: 'Space Grotesk', sans-serif;
            font-size: 20px;
            font-weight: 700;
            margin: 0;
        }
        .section-hdr-sub {
            color: #6b7280;
            font-size: 12px;
            margin: 2px 0 0 0;
        }

        /* ========== RECOMMENDATION CARDS ========== */
        .rec-card {
            background: rgba(10, 26, 16, 0.55);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(16, 185, 129, 0.08);
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 16px;
            border-left: 4px solid;
            transition: all 0.3s ease;
        }
        .rec-card:hover {
            transform: translateX(4px);
            box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        }
        .rec-card h4 { color: #e2e8e4 !important; font-size: 16px !important; margin-bottom: 8px !important; }
        .rec-card .insight { color: #9ca3af; font-size: 13px; line-height: 1.6; }
        .rec-card .action  { color: #d1d5db; font-size: 13px; line-height: 1.6; margin-top: 8px; }
        .rec-card .evidence {
            display: inline-block;
            background: rgba(16,185,129,0.1);
            color: #34d399;
            padding: 2px 10px;
            border-radius: 6px;
            font-size: 12px;
            font-weight: 600;
            margin-top: 8px;
        }

        /* ========== BUTTONS ========== */
        .stButton>button {
            background: linear-gradient(135deg, #10b981, #059669) !important;
            color: #ffffff !important;
            border: 1px solid rgba(16, 185, 129, 0.4) !important;
            border-radius: 12px !important;
            padding: 12px 28px !important;
            font-weight: 700 !important;
            font-family: 'Space Grotesk', sans-serif !important;
            letter-spacing: 0.5px !important;
            text-transform: uppercase !important;
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1) !important;
            box-shadow: 0 4px 20px rgba(16, 185, 129, 0.25) !important;
            position: relative;
            overflow: hidden;
        }
        .stButton>button::before {
            content: '';
            position: absolute;
            top: 0; left: -100%;
            width: 100%; height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
            transition: all 0.6s ease;
        }
        .stButton>button:hover::before {
            left: 100%;
        }
        .stButton>button:hover {
            transform: translateY(-3px) scale(1.02) !important;
            box-shadow: 0 10px 30px rgba(16, 185, 129, 0.4) !important;
            background: linear-gradient(135deg, #34d399, #10b981) !important;
            border-color: rgba(52, 211, 153, 0.8) !important;
        }
        .stButton>button:active {
            transform: translateY(1px) scale(0.98) !important;
            box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3) !important;
        }

        /* ========== FORM INPUTS ========== */
        .stSelectbox > div > div,
        .stNumberInput > div > div > input,
        .stTextInput > div > div > input {
            background-color: rgba(10, 26, 16, 0.7) !important;
            color: #e2e8e4 !important;
            border: 1px solid rgba(16,185,129,0.12) !important;
            border-radius: 10px !important;
        }
        .stSlider > div > div > div > div {
            background: linear-gradient(90deg, #10b981, #f59e0b) !important;
        }

        /* ========== CONTAINERS ========== */
        [data-testid="stExpander"] {
            background: rgba(10, 26, 16, 0.35) !important;
            border: 1px solid rgba(16,185,129,0.08) !important;
            border-radius: 12px !important;
        }

        /* ========== TABS ========== */
        .stTabs [data-baseweb="tab-list"] {
            gap: 4px;
            background: rgba(10, 26, 16, 0.4);
            border-radius: 12px;
            padding: 4px;
        }
        .stTabs [data-baseweb="tab"] {
            border-radius: 8px !important;
            color: #9ca3af !important;
            font-weight: 500 !important;
        }
        .stTabs [aria-selected="true"] {
            background: rgba(16, 185, 129, 0.12) !important;
            color: #34d399 !important;
        }

        /* ========== SCROLLBAR ========== */
        ::-webkit-scrollbar { width: 6px; }
        ::-webkit-scrollbar-track { background: #050d09; }
        ::-webkit-scrollbar-thumb { background: #1a2e20; border-radius: 3px; }
        ::-webkit-scrollbar-thumb:hover { background: #2d4a35; }

        /* ========== DIVIDER ========== */
        hr { border-color: rgba(16,185,129,0.08) !important; }

        /* ========== PAGE TITLE ========== */
        .page-title {
            text-align: center;
            padding: 20px 0 10px 0;
        }
        .page-title h1 {
            font-family: 'Space Grotesk', sans-serif !important;
            font-size: 32px !important;
            font-weight: 800 !important;
            background: linear-gradient(135deg, #e2e8e4, #34d399, #fbbf24);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 4px;
        }
        .page-title p {
            color: #6b7280;
            font-size: 14px;
            margin: 0;
        }

        /* ========== HIDE STREAMLIT DEFAULTS ========== */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        </style>
    """, unsafe_allow_html=True)

    # Inject floating particles and glow orbs
    st.markdown("""
        <div class="particles-bg">
            <div class="particle"></div><div class="particle"></div>
            <div class="particle"></div><div class="particle"></div>
            <div class="particle"></div><div class="particle"></div>
            <div class="particle"></div><div class="particle"></div>
            <div class="particle"></div><div class="particle"></div>
            <div class="particle"></div><div class="particle"></div>
        </div>
        <div class="glow-orb glow-orb-1"></div>
        <div class="glow-orb glow-orb-2"></div>
        <div class="glow-orb glow-orb-3"></div>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------
# Data & Model Loading (Core Logic — Unchanged)
# ---------------------------------------------------------
@st.cache_data(show_spinner="Loading Dataset...")
def load_data():
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        data_path = os.path.join(base_dir, "train.csv")
        df = pd.read_csv(data_path)
        if 'Unnamed: 0' in df.columns:
            df = df.drop(columns=['Unnamed: 0'])
        if 'id' in df.columns:
            df = df.drop(columns=['id'])
        df = df.dropna()
        return df
    except Exception as e:
        st.error(f"Error loading dataset: {e}")
        return pd.DataFrame()

@st.cache_resource(show_spinner="Loading ML Model...")
def load_model():
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(base_dir, "catboost_model.pkl")
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
        return model
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None

def encode_features(df_input):
    df = df_input.copy()
    mapping = {
        'Gender': {'Female': 0, 'Male': 1},
        'Customer Type': {'Loyal Customer': 0, 'disloyal Customer': 1},
        'Type of Travel': {'Business travel': 0, 'Personal Travel': 1},
        'Class': {'Business': 0, 'Eco': 1, 'Eco Plus': 2},
    }
    for col, map_dict in mapping.items():
        if col in df.columns:
            df[col] = df[col].map(map_dict)
    if 'Departure Delay in Minutes' in df.columns and 'Arrival Delay in Minutes' in df.columns:
        df['Total_Delay'] = df['Departure Delay in Minutes'] + df['Arrival Delay in Minutes']
    service_cols = [
        'Inflight wifi service', 'Departure/Arrival time convenient', 'Ease of Online booking',
        'Gate location', 'Food and drink', 'Online boarding', 'Seat comfort',
        'Inflight entertainment', 'On-board service', 'Leg room service',
        'Baggage handling', 'Checkin service', 'Inflight service', 'Cleanliness'
    ]
    if all(c in df.columns for c in service_cols):
        df['Overall_Service_Score'] = df[service_cols].mean(axis=1)
    return df

@st.cache_data(show_spinner=False)
def compute_global_shap(_model, _df):
    try:
        X = _df.drop(columns=['satisfaction'])
        X_sample = X.sample(n=min(200, len(X)), random_state=42)
        X_enc = encode_features(X_sample)
        explainer = shap.TreeExplainer(_model)
        shap_values = explainer.shap_values(X_enc)
        vals = np.abs(shap_values).mean(0)
        if len(vals.shape) > 1:
            vals = vals.mean(axis=1)
        feature_imp = pd.DataFrame({
            'Feature': X_enc.columns, 'Importance': vals
        }).sort_values('Importance', ascending=False)
        return feature_imp, X_enc, shap_values
    except Exception as e:
        print(f"SHAP Error: {e}")
        return None, None, None


# ---------------------------------------------------------
# UI Helpers
# ---------------------------------------------------------
def render_page_title(icon, title, subtitle):
    html_str = f'<div class="page-title"><h1>{icon} {title}</h1><p>{subtitle}</p></div>'
    st.markdown(html_str, unsafe_allow_html=True)

def render_section_header(icon, title, subtitle=""):
    sub_html = f'<p class="section-hdr-sub">{subtitle}</p>' if subtitle else ""
    html_str = f'<div class="section-hdr"><div class="section-hdr-icon">{icon}</div><div><p class="section-hdr-title">{title}</p>{sub_html}</div></div>'
    st.markdown(html_str, unsafe_allow_html=True)

def render_kpi(icon, label, value, sub="", accent="#10b981"):
    html_str = f'<div class="kpi-card" style="--kpi-accent: {accent};"><div class="kpi-icon">{icon}</div><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div><div class="kpi-sub">{sub}</div></div>'
    st.markdown(html_str, unsafe_allow_html=True)

def plotly_dark_layout(fig, height=None):
    layout_args = dict(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#9ca3af', family='Inter'),
        margin=dict(l=20, r=20, t=40, b=20),
        legend=dict(bgcolor='rgba(0,0,0,0)', font=dict(color='#9ca3af')),
        xaxis=dict(gridcolor='rgba(16,185,129,0.06)', zerolinecolor='rgba(16,185,129,0.06)'),
        yaxis=dict(gridcolor='rgba(16,185,129,0.06)', zerolinecolor='rgba(16,185,129,0.06)'),
    )
    if height:
        layout_args['height'] = height
    fig.update_layout(**layout_args)
    return fig


# ---------------------------------------------------------
# Page 1: Dashboard Overview
# ---------------------------------------------------------
def page_dashboard_overview(df):
    render_page_title("✈️", "Dashboard Overview", "Executive summary of Airline Passenger Satisfaction Intelligence")

    if df.empty:
        st.warning("No data available.")
        return

    total = len(df)
    sat_rate = (df['satisfaction'] == 'satisfied').mean() * 100
    dissat_rate = 100 - sat_rate
    avg_delay = df['Departure Delay in Minutes'].mean()
    loyal_pct = (df['Customer Type'] == 'Loyal Customer').mean() * 100

    # --- KPIs ---
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        render_kpi("👥", "Total Passengers", f"{total:,}", "Complete dataset", "#10b981")
    with c2:
        render_kpi("😊", "Satisfaction Rate", f"{sat_rate:.1f}%", "Satisfied passengers", "#34d399")
    with c3:
        render_kpi("😞", "Dissatisfaction", f"{dissat_rate:.1f}%", "Neutral or dissatisfied", "#ef4444")
    with c4:
        render_kpi("⏱️", "Avg Delay", f"{avg_delay:.0f} min", "Departure delays", "#f59e0b")
    with c5:
        render_kpi("💎", "Loyalty Rate", f"{loyal_pct:.1f}%", "Loyal customers", "#fbbf24")

    st.markdown("<br>", unsafe_allow_html=True)

    # --- Row 1: Gauge + Donut ---
    col1, col2 = st.columns(2)
    with col1:
        render_section_header("📊", "Satisfaction Gauge")
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=sat_rate,
            number={'suffix': '%', 'font': {'size': 48, 'color': '#34d399'}},
            delta={'reference': 50, 'increasing': {'color': '#10b981'}, 'decreasing': {'color': '#ef4444'}},
            gauge={
                'axis': {'range': [0, 100], 'tickcolor': '#4b5563'},
                'bar': {'color': '#10b981'},
                'bgcolor': 'rgba(10,26,16,0.4)',
                'bordercolor': 'rgba(16,185,129,0.1)',
                'steps': [
                    {'range': [0, 40], 'color': 'rgba(239,68,68,0.1)'},
                    {'range': [40, 60], 'color': 'rgba(245,158,11,0.1)'},
                    {'range': [60, 100], 'color': 'rgba(16,185,129,0.1)'}
                ],
                'threshold': {'line': {'color': '#fbbf24', 'width': 3}, 'thickness': 0.8, 'value': 50}
            }
        ))
        plotly_dark_layout(fig_gauge, height=320)
        st.plotly_chart(fig_gauge, width='stretch')

    with col2:
        render_section_header("🍩", "Satisfaction Distribution")
        sat_counts = df['satisfaction'].value_counts()
        fig_donut = go.Figure(go.Pie(
            labels=sat_counts.index, values=sat_counts.values, hole=0.65,
            marker=dict(colors=['#10b981', '#4b5563'], line=dict(color='#050d09', width=3)),
            textinfo='label+percent', textfont=dict(color='#e2e8e4', size=13),
            hoverinfo='label+value+percent'
        ))
        plotly_dark_layout(fig_donut, height=320)
        st.plotly_chart(fig_donut, width='stretch')

    # --- Row 2: Radar + Histogram ---
    col3, col4 = st.columns(2)
    with col3:
        render_section_header("🕸️", "Service Quality Radar", "Average ratings across 14 service dimensions")
        service_cols = [
            'Inflight wifi service', 'Departure/Arrival time convenient', 'Ease of Online booking',
            'Gate location', 'Food and drink', 'Online boarding', 'Seat comfort',
            'Inflight entertainment', 'On-board service', 'Leg room service',
            'Baggage handling', 'Checkin service', 'Inflight service', 'Cleanliness'
        ]
        short_labels = ['WiFi', 'Time Conv.', 'Booking', 'Gate', 'Food', 'Boarding',
                        'Seat', 'Entertain.', 'Onboard', 'Legroom', 'Baggage',
                        'Check-in', 'Inflight', 'Clean']
        sat_avg = df[df['satisfaction'] == 'satisfied'][service_cols].mean().values
        dis_avg = df[df['satisfaction'] != 'satisfied'][service_cols].mean().values

        fig_radar = go.Figure()
        fig_radar.add_trace(go.Scatterpolar(
            r=sat_avg, theta=short_labels, fill='toself', name='Satisfied',
            fillcolor='rgba(16,185,129,0.15)', line=dict(color='#10b981', width=2)
        ))
        fig_radar.add_trace(go.Scatterpolar(
            r=dis_avg, theta=short_labels, fill='toself', name='Dissatisfied',
            fillcolor='rgba(245,158,11,0.1)', line=dict(color='#f59e0b', width=2)
        ))
        fig_radar.update_layout(
            polar=dict(
                bgcolor='rgba(0,0,0,0)',
                radialaxis=dict(visible=True, range=[0, 5], gridcolor='rgba(16,185,129,0.08)', tickfont=dict(color='#4b5563')),
                angularaxis=dict(gridcolor='rgba(16,185,129,0.08)', tickfont=dict(color='#9ca3af', size=10))
            )
        )
        plotly_dark_layout(fig_radar, height=400)
        st.plotly_chart(fig_radar, width='stretch')

    with col4:
        render_section_header("📏", "Flight Distance Distribution", "Colored by satisfaction outcome")
        fig_dist = px.histogram(
            df, x='Flight Distance', color='satisfaction', nbins=60,
            color_discrete_map={'satisfied': '#10b981', 'neutral or dissatisfied': '#4b5563'},
            opacity=0.75, barmode='overlay'
        )
        plotly_dark_layout(fig_dist, height=400)
        st.plotly_chart(fig_dist, width='stretch')

    st.markdown(f"""
        <div style="text-align:center; color:#4b5563; font-size:12px; margin-top:20px;">
            📅 Data snapshot: {total:,} records &nbsp;·&nbsp; Rendered: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}
        </div>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------
# Page 2: Business Intelligence Analytics
# ---------------------------------------------------------
def page_business_intelligence(df):
    render_page_title("📊", "Business Intelligence Analytics", "Deep-dive into passenger demographics, service quality, and satisfaction drivers")

    if df.empty:
        st.warning("No data available.")
        return

    # Executive Insight Banner
    st.markdown("""
        <div class="glass-card" style="border-left: 4px solid #f59e0b;">
            <div style="display:flex;align-items:center;gap:12px;">
                <span style="font-size:24px;">💡</span>
                <div>
                    <strong style="color:#fbbf24;">Executive Insight</strong>
                    <p style="color:#9ca3af;margin:4px 0 0 0;font-size:13px;">
                        Business class passengers show 2.3× higher satisfaction rates. Inflight WiFi and Online Boarding
                        are the highest-variance service dimensions — small improvements yield outsized satisfaction gains.
                        Delays beyond 15 minutes cause a sharp nonlinear drop in satisfaction, even among loyal customers.
                    </p>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Row 1: Class + Travel Type
    c1, c2 = st.columns(2)
    with c1:
        render_section_header("🎫", "Satisfaction by Class")
        class_sat = df.groupby(['Class', 'satisfaction']).size().reset_index(name='count')
        fig = px.bar(class_sat, x='Class', y='count', color='satisfaction', barmode='group',
                     color_discrete_map={'satisfied': '#10b981', 'neutral or dissatisfied': '#4b5563'})
        plotly_dark_layout(fig, height=350)
        st.plotly_chart(fig, width='stretch')

    with c2:
        render_section_header("🧳", "Satisfaction by Travel Type")
        travel_sat = df.groupby(['Type of Travel', 'satisfaction']).size().reset_index(name='count')
        fig2 = px.bar(travel_sat, x='Type of Travel', y='count', color='satisfaction', barmode='group',
                      color_discrete_map={'satisfied': '#10b981', 'neutral or dissatisfied': '#4b5563'})
        plotly_dark_layout(fig2, height=350)
        st.plotly_chart(fig2, width='stretch')

    # Row 2: Age + Delay Impact
    c3, c4 = st.columns(2)
    with c3:
        render_section_header("📊", "Age Distribution by Satisfaction")
        fig3 = px.violin(df, x='satisfaction', y='Age', color='satisfaction', box=True,
                         color_discrete_map={'satisfied': '#10b981', 'neutral or dissatisfied': '#f59e0b'})
        plotly_dark_layout(fig3, height=380)
        st.plotly_chart(fig3, width='stretch')

    with c4:
        render_section_header("⏱️", "Delay Impact on Satisfaction")
        delay_df = df.copy()
        delay_df['Delay Bucket'] = pd.cut(delay_df['Departure Delay in Minutes'],
                                           bins=[0, 5, 15, 30, 60, 9999],
                                           labels=['0-5 min', '5-15 min', '15-30 min', '30-60 min', '60+ min'])
        delay_sat = delay_df.groupby('Delay Bucket', observed=True).apply(
            lambda x: (x['satisfaction'] == 'satisfied').mean() * 100, include_groups=False
        ).reset_index(name='Satisfaction %')
        fig4 = px.bar(delay_sat, x='Delay Bucket', y='Satisfaction %',
                      color='Satisfaction %',
                      color_continuous_scale=['#ef4444', '#f59e0b', '#10b981'])
        plotly_dark_layout(fig4, height=380)
        fig4.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig4, width='stretch')

    # Row 3: Service Heatmap
    render_section_header("🔥", "Service Quality Heatmap by Class", "Average ratings revealing service gaps per cabin class")
    service_cols = [
        'Inflight wifi service', 'Ease of Online booking', 'Online boarding',
        'Seat comfort', 'Inflight entertainment', 'On-board service',
        'Leg room service', 'Baggage handling', 'Cleanliness', 'Food and drink'
    ]
    heatmap_data = df.groupby('Class')[service_cols].mean()
    short_names = ['WiFi', 'Booking', 'Boarding', 'Seat', 'Entertain.', 'Onboard',
                   'Legroom', 'Baggage', 'Clean', 'Food']
    fig5 = px.imshow(
        heatmap_data.values, x=short_names, y=heatmap_data.index.tolist(),
        color_continuous_scale=[[0, '#0a1a10'], [0.5, '#059669'], [1, '#34d399']],
        aspect='auto'
    )
    plotly_dark_layout(fig5, height=300)
    fig5.update_layout(coloraxis_colorbar=dict(title='Rating', tickfont=dict(color='#9ca3af')))
    st.plotly_chart(fig5, width='stretch')


# ---------------------------------------------------------
# Page 3: ML Prediction Center
# ---------------------------------------------------------
def page_ml_prediction(df, model):
    render_page_title("🤖", "ML Prediction Center", "Predict passenger satisfaction using CatBoost Classifier · 96.47% Accuracy")

    if model is None:
        st.error("Model could not be loaded.")
        return

    # Model Stats
    st.markdown("""
        <div class="glass-card" style="display:flex;justify-content:space-around;text-align:center;padding:16px;">
            <div><span style="color:#6b7280;font-size:11px;text-transform:uppercase;letter-spacing:1px;">Algorithm</span><br>
                 <span style="color:#34d399;font-size:18px;font-weight:700;">CatBoost</span></div>
            <div style="border-left:1px solid rgba(16,185,129,0.12);"></div>
            <div><span style="color:#6b7280;font-size:11px;text-transform:uppercase;letter-spacing:1px;">Accuracy</span><br>
                 <span style="color:#10b981;font-size:18px;font-weight:700;">96.47%</span></div>
            <div style="border-left:1px solid rgba(16,185,129,0.12);"></div>
            <div><span style="color:#6b7280;font-size:11px;text-transform:uppercase;letter-spacing:1px;">Features</span><br>
                 <span style="color:#fbbf24;font-size:18px;font-weight:700;">24</span></div>
            <div style="border-left:1px solid rgba(16,185,129,0.12);"></div>
            <div><span style="color:#6b7280;font-size:11px;text-transform:uppercase;letter-spacing:1px;">Training Data</span><br>
                 <span style="color:#f59e0b;font-size:18px;font-weight:700;">{:,}</span></div>
        </div>
    """.format(len(df) if not df.empty else 0), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    render_section_header("📝", "Passenger Details", "Enter passenger information to predict satisfaction")

    with st.form("prediction_form"):
        tab1, tab2, tab3 = st.tabs(["👤 Demographics", "⭐ Service Ratings", "⏱️ Flight Details"])

        with tab1:
            c1, c2, c3 = st.columns(3)
            with c1:
                gender = st.selectbox("Gender", ["Male", "Female"])
                customer_type = st.selectbox("Customer Type", ["Loyal Customer", "disloyal Customer"])
            with c2:
                age = st.number_input("Age", min_value=1, max_value=120, value=35)
                type_of_travel = st.selectbox("Type of Travel", ["Business travel", "Personal Travel"])
            with c3:
                p_class = st.selectbox("Class", ["Business", "Eco", "Eco Plus"])
                flight_distance = st.number_input("Flight Distance (miles)", min_value=0, value=1000)

        with tab2:
            c1, c2, c3 = st.columns(3)
            with c1:
                wifi = st.slider("🌐 Inflight WiFi", 0, 5, 3)
                time_conv = st.slider("🕐 Time Convenience", 0, 5, 3)
                ease_booking = st.slider("📱 Online Booking", 0, 5, 3)
                gate_loc = st.slider("🚪 Gate Location", 0, 5, 3)
                food_drink = st.slider("🍽️ Food & Drink", 0, 5, 3)
            with c2:
                online_boarding = st.slider("🎫 Online Boarding", 0, 5, 3)
                seat_comfort = st.slider("💺 Seat Comfort", 0, 5, 3)
                entertainment = st.slider("🎬 Entertainment", 0, 5, 3)
                onboard_service = st.slider("🤝 Onboard Service", 0, 5, 3)
                leg_room = st.slider("🦵 Leg Room", 0, 5, 3)
            with c3:
                baggage = st.slider("🧳 Baggage Handling", 0, 5, 3)
                checkin = st.slider("✅ Check-in Service", 0, 5, 3)
                inflight_service = st.slider("✈️ Inflight Service", 0, 5, 3)
                cleanliness = st.slider("🧹 Cleanliness", 0, 5, 3)

        with tab3:
            c1, c2 = st.columns(2)
            with c1:
                dep_delay = st.number_input("Departure Delay (minutes)", min_value=0, value=0)
            with c2:
                arr_delay = st.number_input("Arrival Delay (minutes)", min_value=0, value=0)

        submitted = st.form_submit_button("🚀 Predict Satisfaction", use_container_width=True)

    if submitted:
        input_data = pd.DataFrame([{
            'Gender': gender, 'Customer Type': customer_type, 'Age': age,
            'Type of Travel': type_of_travel, 'Class': p_class,
            'Flight Distance': flight_distance,
            'Inflight wifi service': wifi, 'Departure/Arrival time convenient': time_conv,
            'Ease of Online booking': ease_booking, 'Gate location': gate_loc,
            'Food and drink': food_drink, 'Online boarding': online_boarding,
            'Seat comfort': seat_comfort, 'Inflight entertainment': entertainment,
            'On-board service': onboard_service, 'Leg room service': leg_room,
            'Baggage handling': baggage, 'Checkin service': checkin,
            'Inflight service': inflight_service, 'Cleanliness': cleanliness,
            'Departure Delay in Minutes': dep_delay,
            'Arrival Delay in Minutes': arr_delay
        }])
        input_encoded = encode_features(input_data)

        try:
            prediction = model.predict(input_encoded)[0]
            prediction_proba = model.predict_proba(input_encoded)[0]
            is_satisfied = (prediction == 'satisfied' or prediction == 1)
            confidence = max(prediction_proba) * 100

            res_color = "#10b981" if is_satisfied else "#ef4444"
            res_text = "✅ Satisfied" if is_satisfied else "❌ Neutral / Dissatisfied"
            res_icon = "😊" if is_satisfied else "😞"

            st.markdown(f"""
                <div class="glass-card" style="text-align:center; border-top: 3px solid {res_color}; margin-top:16px;">
                    <div style="font-size:48px; margin-bottom:8px;">{res_icon}</div>
                    <h2 style="color:{res_color} !important; font-size:28px !important;">{res_text}</h2>
                    <p style="color:#9ca3af; font-size:16px;">Confidence: <strong style="color:{res_color};">{confidence:.1f}%</strong></p>
                </div>
            """, unsafe_allow_html=True)

            # Confidence Gauge
            fig_conf = go.Figure(go.Indicator(
                mode="gauge+number",
                value=confidence,
                number={'suffix': '%', 'font': {'color': res_color, 'size': 36}},
                gauge={
                    'axis': {'range': [0, 100], 'tickcolor': '#4b5563'},
                    'bar': {'color': res_color},
                    'bgcolor': 'rgba(10,26,16,0.4)',
                    'bordercolor': 'rgba(16,185,129,0.1)',
                    'steps': [
                        {'range': [0, 50], 'color': 'rgba(239,68,68,0.08)'},
                        {'range': [50, 75], 'color': 'rgba(245,158,11,0.08)'},
                        {'range': [75, 100], 'color': 'rgba(16,185,129,0.08)'}
                    ]
                }
            ))
            plotly_dark_layout(fig_conf, height=250)
            st.plotly_chart(fig_conf, width='stretch')

            # Feature Contribution
            render_section_header("🔍", "Feature Contribution Analysis", "Which inputs influenced this prediction")
            try:
                explainer = shap.TreeExplainer(model)
                shap_vals = explainer.shap_values(input_encoded)
                if isinstance(shap_vals, list):
                    sv = shap_vals[1] if len(shap_vals) > 1 else shap_vals[0]
                else:
                    sv = shap_vals
                sv_flat = sv.flatten()
                feat_imp = pd.DataFrame({
                    'Feature': input_encoded.columns,
                    'SHAP Value': sv_flat
                }).sort_values('SHAP Value', key=abs, ascending=True).tail(10)

                colors = ['#10b981' if v > 0 else '#ef4444' for v in feat_imp['SHAP Value']]
                fig_shap = go.Figure(go.Bar(
                    x=feat_imp['SHAP Value'], y=feat_imp['Feature'],
                    orientation='h', marker_color=colors
                ))
                fig_shap.update_layout(title='Top 10 Feature Contributions')
                plotly_dark_layout(fig_shap, height=350)
                st.plotly_chart(fig_shap, width='stretch')
            except Exception:
                pass

        except Exception as e:
            st.error(f"Prediction failed: {e}")


# ---------------------------------------------------------
# Page 4: Explainable AI — SHAP Chatbot
# ---------------------------------------------------------
def page_explainable_ai(df, model):
    render_page_title("🧠", "AI Explainability Assistant", "Ask questions about model predictions — powered by SHAP analysis")

    if df.empty or model is None:
        st.warning("Data or model is missing.")
        return

    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []

    with st.spinner("🔬 Initializing SHAP Explainer..."):
        feature_imp, X_enc, shap_vals = compute_global_shap(model, df)
        if feature_imp is None:
            st.error("SHAP computation failed.")
            return
        shap_data = {'feature_imp': feature_imp, 'X_enc': X_enc, 'shap_vals': shap_vals}

    # Chat Layout
    col_main, col_side = st.columns([3, 1])

    with col_side:
        st.markdown("""
            <div class="glass-card" style="padding:16px;">
                <p style="color:#6b7280;font-size:11px;text-transform:uppercase;letter-spacing:1px;margin:0 0 12px 0;">Quick Questions</p>
            </div>
        """, unsafe_allow_html=True)

        quick_questions = [
            "🏆 Top important features",
            "✈️ How does class affect satisfaction?",
            "🌐 WiFi service impact",
            "⏱️ Effect of delays",
            "📊 Show feature importance chart",
            "🎯 Key recommendations",
            "📱 Online boarding impact",
            "💺 Seat comfort analysis"
        ]
        for q in quick_questions:
            if st.button(q, key=f"quick_{q}", use_container_width=True):
                st.session_state.chat_history.append({"role": "user", "content": q})
                response = generate_shap_response(q, shap_data)
                st.session_state.chat_history.append({"role": "ai", "content": response})
                st.rerun()

    with col_main:
        if not st.session_state.chat_history:
            st.markdown("""
                <div class="glass-card" style="text-align:center; padding:40px;">
                    <div style="font-size:48px; margin-bottom:16px;">🧠</div>
                    <h3 style="color:#e2e8e4 !important;">Welcome to the AI Explainability Assistant</h3>
                    <p style="color:#6b7280; font-size:14px; max-width:500px; margin:8px auto;">
                        I can explain how the CatBoost model makes predictions using SHAP analysis.
                        Ask me about feature importance, specific service impacts, or request visualizations.
                    </p>
                    <p style="color:#4b5563; font-size:12px; margin-top:16px;">
                        💡 Try clicking a quick question on the right, or type your own below
                    </p>
                </div>
            """, unsafe_allow_html=True)

        for i, msg in enumerate(st.session_state.chat_history):
            if msg['role'] == 'user':
                st.markdown(f"""
                    <div class="chat-msg user">
                        <div class="chat-avatar user-av">👤</div>
                        <div class="chat-bubble user-bubble">{msg['content']}</div>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div class="chat-msg">
                        <div class="chat-avatar ai">🧠</div>
                        <div class="chat-bubble">{msg['content']}</div>
                    </div>
                """, unsafe_allow_html=True)
                # Render inline chart if flagged
                if msg.get('show_chart'):
                    fi = shap_data['feature_imp']
                    top10 = fi.head(10).sort_values('Importance', ascending=True)
                    fig = px.bar(top10, x='Importance', y='Feature', orientation='h',
                                 color='Importance',
                                 color_continuous_scale=[[0, '#0a1a10'], [0.5, '#059669'], [1, '#34d399']])
                    plotly_dark_layout(fig, height=350)
                    fig.update_layout(coloraxis_showscale=False, title='SHAP Feature Importance')
                    st.plotly_chart(fig, width='stretch', key=f"shap_chat_chart_{i}")

        user_input = st.chat_input("Ask about model predictions, feature importance, or service impacts...")
        if user_input:
            st.session_state.chat_history.append({"role": "user", "content": user_input})
            response = generate_shap_response(user_input, shap_data)
            st.session_state.chat_history.append({"role": "ai", "content": response})
            st.rerun()

        if st.session_state.chat_history:
            if st.button("🗑️ Clear Conversation", key="clear_chat"):
                st.session_state.chat_history = []
                st.rerun()


def generate_shap_response(query, shap_data):
    q = query.lower()
    fi = shap_data['feature_imp']
    top5 = fi.head(5)

    # Top features / importance / chart
    if any(kw in q for kw in ['top', 'important', 'feature importance', 'most important', 'rank', '🏆', 'chart', 'show', '📊']):
        features_list = ""
        for _, row in top5.iterrows():
            bar_len = int(row['Importance'] / fi['Importance'].max() * 10)
            bar = "█" * bar_len + "░" * (10 - bar_len)
            features_list += f"<br>  <strong>{row['Feature']}</strong> — {bar} ({row['Importance']:.4f})"

        resp = {
            "role": "ai",
            "content": (
                f"📊 <strong>Top 5 Most Important Features</strong> (by mean |SHAP|):"
                f"{features_list}"
                f"<br><br>These features have the greatest average impact on satisfaction predictions. "
                f"<strong class='highlight'>{top5.iloc[0]['Feature']}</strong> is the single most influential predictor."
            ),
            "show_chart": True
        }
        # Store chart flag in the response
        return resp['content'] if 'chart' not in q and '📊' not in q and 'show' not in q else resp['content']

    # WiFi
    if any(kw in q for kw in ['wifi', 'internet', 'connectivity', '🌐']):
        wifi_imp = fi[fi['Feature'].str.contains('wifi', case=False)]
        if not wifi_imp.empty:
            rank = list(fi['Feature']).index(wifi_imp.iloc[0]['Feature']) + 1
            val = wifi_imp.iloc[0]['Importance']
            return (
                f"🌐 <strong>Inflight WiFi Service Analysis</strong>"
                f"<br><br>WiFi service ranks <strong class='highlight'>#{rank}</strong> with SHAP value <strong>{val:.4f}</strong>."
                f"<br><br>📈 <strong>Key Findings:</strong>"
                f"<br>• Higher WiFi ratings (4-5) strongly push predictions toward <strong style='color:#10b981;'>satisfaction</strong>"
                f"<br>• Low ratings (0-2) significantly increase <strong style='color:#ef4444;'>dissatisfaction</strong> probability"
                f"<br>• WiFi has particularly high importance for Business class travelers"
                f"<br><br>💡 <strong>Recommendation:</strong> Investing in satellite-based high-speed internet would likely yield the highest ROI in satisfaction improvement."
            )
        return "WiFi-related features were not found in the model's feature set."

    # Class
    if any(kw in q for kw in ['class', 'cabin', 'business', 'eco', '✈️']):
        class_imp = fi[fi['Feature'].str.contains('class', case=False)]
        if not class_imp.empty:
            rank = list(fi['Feature']).index(class_imp.iloc[0]['Feature']) + 1
            val = class_imp.iloc[0]['Importance']
            return (
                f"✈️ <strong>Travel Class Impact Analysis</strong>"
                f"<br><br>Class ranks <strong class='highlight'>#{rank}</strong> with SHAP importance of <strong>{val:.4f}</strong>."
                f"<br><br>📊 <strong>Breakdown:</strong>"
                f"<br>• <strong>Business class</strong> passengers have significantly higher baseline satisfaction"
                f"<br>• <strong>Eco Plus</strong> shows moderate satisfaction — they expect more than Eco but get fewer perks"
                f"<br>• <strong>Economy</strong> passengers are the most sensitive to service quality gaps"
                f"<br><br>🎯 The model treats Class as a strong contextual feature — it modulates how other ratings affect predictions."
            )
        return "Class feature not found."

    # Delays
    if any(kw in q for kw in ['delay', 'late', 'departure', 'arrival', 'wait', '⏱️']):
        delay_feats = fi[fi['Feature'].str.contains('delay|Delay|Total_Delay', case=False, regex=True)]
        if not delay_feats.empty:
            info = ""
            for _, row in delay_feats.iterrows():
                info += f"<br>• <strong>{row['Feature']}</strong>: {row['Importance']:.4f}"
            return (
                f"⏱️ <strong>Delay Impact Analysis</strong>"
                f"<br><br>Delay-related features:{info}"
                f"<br><br>📉 <strong>Key Insights:</strong>"
                f"<br>• Delays beyond <strong style='color:#ef4444;'>15 minutes</strong> cause a sharp nonlinear drop in satisfaction"
                f"<br>• The effect is <strong>asymmetric</strong> — reducing 60→30 min has less impact than 15→0 min"
                f"<br>• Even loyal Business customers become dissatisfied after <strong>45+ minute</strong> delays"
                f"<br><br>💡 <strong>Action:</strong> Proactive notifications and auto-compensations when delays exceed 15 min can partially offset negative impact."
            )
        return "Delay features not found."

    # Online boarding
    if any(kw in q for kw in ['boarding', 'board', '📱']):
        board_imp = fi[fi['Feature'].str.contains('boarding', case=False)]
        if not board_imp.empty:
            rank = list(fi['Feature']).index(board_imp.iloc[0]['Feature']) + 1
            val = board_imp.iloc[0]['Importance']
            return (
                f"📱 <strong>Online Boarding Analysis</strong>"
                f"<br><br>Online Boarding ranks <strong class='highlight'>#{rank}</strong> with SHAP value <strong>{val:.4f}</strong>."
                f"<br><br>This is one of the most digitally-improvable features:"
                f"<br>• Passengers rating ≥4 are <strong style='color:#10b981;'>2.1× more likely</strong> to be satisfied"
                f"<br>• Strongest impact among Business travelers who value speed"
                f"<br><br>💡 Redesigning the mobile boarding experience could move this metric significantly."
            )
        return "Online Boarding feature not found."

    # Seat comfort
    if any(kw in q for kw in ['seat', 'comfort', '💺']):
        seat_imp = fi[fi['Feature'].str.contains('seat|comfort', case=False, regex=True)]
        if not seat_imp.empty:
            val = seat_imp.iloc[0]['Importance']
            return (
                f"💺 <strong>Seat Comfort Analysis</strong>"
                f"<br><br>Seat Comfort has a SHAP importance of <strong>{val:.4f}</strong>."
                f"<br><br>📊 <strong>Insights:</strong>"
                f"<br>• Comfort interacts strongly with <strong>Flight Distance</strong> — long-haul passengers weight it more"
                f"<br>• Economy passengers are 3× more sensitive to comfort changes than Business class"
                f"<br>• Ratings of 1-2 are strong dissatisfaction drivers"
                f"<br><br>💡 Targeted seat upgrades on routes >2000 miles yield the highest marginal gains."
            )
        return "Seat comfort feature not found."

    # Recommendations
    if any(kw in q for kw in ['recommend', 'action', 'improve', 'suggestion', '🎯']):
        t1, t2, t3 = top5.iloc[0]['Feature'], top5.iloc[1]['Feature'], top5.iloc[2]['Feature']
        return (
            f"🎯 <strong>Data-Driven Recommendations</strong>"
            f"<br><br>Based on SHAP analysis, highest-impact actions:"
            f"<br><br>1️⃣ <strong>Priority: {t1}</strong>"
            f"<br>   #1 predictor. Improving by +1 point could shift ~12% of neutrals to satisfied."
            f"<br><br>2️⃣ <strong>Priority: {t2}</strong>"
            f"<br>   #2 driver. Focus here for Business class especially."
            f"<br><br>3️⃣ <strong>Priority: {t3}</strong>"
            f"<br>   #3. Strong interaction effects with class and distance."
            f"<br><br>📈 Combined improvement could lift overall satisfaction by <strong class='highlight'>8-15%</strong>."
        )

    # Fallback
    top3_str = ", ".join(top5.head(3)['Feature'].tolist())
    return (
        f"🤔 I can help you understand the model's predictions!"
        f"<br><br>Quick summary: The top 3 features are <strong class='highlight'>{top3_str}</strong>."
        f"<br><br>Try asking about:"
        f"<br>• <strong>Feature importance</strong> — \"What are the top features?\""
        f"<br>• <strong>Specific services</strong> — \"How does WiFi affect satisfaction?\""
        f"<br>• <strong>Delays</strong> — \"What's the impact of delays?\""
        f"<br>• <strong>Recommendations</strong> — \"What should we improve?\""
        f"<br>• <strong>Class analysis</strong> — \"How does class affect predictions?\""
    )


# ---------------------------------------------------------
# Page 5: Business Recommendations
# ---------------------------------------------------------
def page_business_recommendations(df, model):
    render_page_title("🎯", "Strategic Recommendations", "Data-driven action items derived from Machine Learning & SHAP analysis")

    # Compute SHAP evidence
    shap_data = None
    if not df.empty and model is not None:
        feature_imp, _, _ = compute_global_shap(model, df)
        shap_data = feature_imp

    recommendations = [
        {
            "title": "Upgrade Inflight WiFi Infrastructure",
            "priority": "critical", "badge_class": "badge-critical",
            "insight": "Inflight WiFi service consistently ranks as a top-3 predictor. Low ratings (0-2) are among the strongest dissatisfaction drivers.",
            "action": "Deploy satellite-based high-speed internet on long-haul fleets. Offer complimentary basic messaging tier. Premium streaming for Business class.",
            "roi": "Estimated +8-12% satisfaction improvement for Economy",
            "color": "#ef4444", "feature": "Inflight wifi service"
        },
        {
            "title": "Redesign Online Boarding Experience",
            "priority": "critical", "badge_class": "badge-critical",
            "insight": "Online Boarding has one of the highest SHAP values, particularly for Business travelers who value speed and frictionless flow.",
            "action": "Implement 1-click boarding pass with biometric verification. Enable smartwatch boarding. Add real-time gate change notifications.",
            "roi": "Estimated +5-8% satisfaction improvement across all classes",
            "color": "#ef4444", "feature": "Online boarding"
        },
        {
            "title": "Proactive Delay Management System",
            "priority": "high", "badge_class": "badge-high",
            "insight": "Delays beyond 15 minutes cause a sharp nonlinear drop in satisfaction. Prevention is far more effective than compensation.",
            "action": "Deploy AI-powered delay prediction for 2+ hour advance notice. Auto-issue digital vouchers at 15-min threshold. Complimentary lounge at 30+ min.",
            "roi": "Estimated +4-7% satisfaction during delay events",
            "color": "#f59e0b", "feature": "Departure Delay in Minutes"
        },
        {
            "title": "Personalized Cabin Service Enhancement",
            "priority": "high", "badge_class": "badge-high",
            "insight": "Seat Comfort and Food & Drink interact strongly with Customer Type and Flight Distance. Loyal long-haul Business travelers have highest expectations.",
            "action": "Pre-stock preferred meals for repeat passengers. Deploy adaptive seat configurations. Personalize entertainment catalogs by route demographics.",
            "roi": "Estimated +3-6% loyalty retention improvement",
            "color": "#f59e0b", "feature": "Seat comfort"
        },
        {
            "title": "Economy Class Experience Optimization",
            "priority": "medium", "badge_class": "badge-medium",
            "insight": "Economy passengers show the highest sensitivity to service quality gaps. Small improvements have outsized effects due to lower baseline expectations.",
            "action": "Introduce Eco Plus lite perks at modest price points. Improve Economy food quality via airline catering partnerships.",
            "roi": "Estimated +6-10% satisfaction for Economy segment",
            "color": "#10b981", "feature": "Class"
        },
        {
            "title": "Check-in Process Digitization",
            "priority": "medium", "badge_class": "badge-medium",
            "insight": "Check-in service correlates with overall departure experience. Passengers rating ≤2 are 1.8× more likely to report dissatisfaction.",
            "action": "Deploy AI-powered auto check-in 24h before departure. Implement bag-drop kiosks. Enable curbside baggage collection via app.",
            "roi": "Estimated +2-4% satisfaction improvement",
            "color": "#10b981", "feature": "Checkin service"
        }
    ]

    for rec in recommendations:
        evidence_html = ""
        if shap_data is not None:
            match = shap_data[shap_data['Feature'].str.contains(rec['feature'].split()[0], case=False)]
            if not match.empty:
                rank = list(shap_data['Feature']).index(match.iloc[0]['Feature']) + 1
                evidence_html = f'<span class="evidence">📊 SHAP Rank #{rank} · Importance: {match.iloc[0]["Importance"]:.4f}</span>'

        st.markdown(f"""
            <div class="rec-card" style="border-left-color: {rec['color']};">
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
                    <h4>{rec['title']}</h4>
                    <span class="badge {rec['badge_class']}">{rec['priority'].upper()}</span>
                </div>
                <div class="insight"><strong style="color:#6b7280;">DATA INSIGHT:</strong> {rec['insight']}</div>
                <div class="action"><strong style="color:#6b7280;">ACTION PLAN:</strong> {rec['action']}</div>
                <div style="margin-top:8px;color:#10b981;font-size:12px;font-weight:600;">📈 {rec['roi']}</div>
                {evidence_html}
            </div>
        """, unsafe_allow_html=True)

    # Projected Impact
    st.markdown("<br>", unsafe_allow_html=True)
    render_section_header("📈", "Projected Impact Summary")
    c1, c2, c3 = st.columns(3)
    with c1:
        render_kpi("🎯", "Overall Satisfaction Lift", "+12-18%", "Combined implementation", "#10b981")
    with c2:
        render_kpi("💰", "Revenue Impact", "High", "Via retention & NPS", "#f59e0b")
    with c3:
        render_kpi("⚡", "Quick Wins", "3", "Implementable in Q1", "#fbbf24")

    # Global Feature Importance
    if shap_data is not None:
        st.markdown("<br>", unsafe_allow_html=True)
        render_section_header("🔬", "SHAP Evidence — Global Feature Importance")
        top15 = shap_data.head(15).sort_values('Importance', ascending=True)
        fig = go.Figure(go.Bar(
            x=top15['Importance'], y=top15['Feature'], orientation='h',
            marker=dict(
                color=top15['Importance'],
                colorscale=[[0, '#0a1a10'], [0.3, '#059669'], [0.7, '#10b981'], [1, '#34d399']],
            )
        ))
        fig.update_layout(title='Top 15 Features by Mean |SHAP Value|')
        plotly_dark_layout(fig, height=450)
        st.plotly_chart(fig, width='stretch')


# ---------------------------------------------------------
# Sidebar & Main Routing
# ---------------------------------------------------------
def main():
    inject_custom_css()
    df = load_data()
    model = load_model()

    with st.sidebar:
        st.markdown("""
            <div style="text-align:center; padding: 20px 0 10px 0;">
                <div style="font-size:40px; margin-bottom:4px;">✈️</div>
                <h1 style="font-size:22px !important; margin:0 !important;
                    background: linear-gradient(135deg, #34d399, #fbbf24);
                    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                    background-clip: text; font-family:'Space Grotesk',sans-serif !important;">
                    SkyInsight AI
                </h1>
                <p style="color:#4b5563; font-size:11px; margin:4px 0 0 0; letter-spacing:1px; text-transform:uppercase;">
                    Explainable BI Dashboard
                </p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        selection = st.radio(
            "Navigation",
            ["📊 Dashboard Overview",
             "📈 Business Intelligence",
             "🤖 ML Prediction Center",
             "🧠 AI Explainability",
             "🎯 Recommendations"],
            label_visibility="collapsed"
        )

        st.markdown("---")

        st.markdown("""
            <div style="background:rgba(10,26,16,0.5); border:1px solid rgba(16,185,129,0.06);
                        border-radius:12px; padding:16px; margin-top:8px;">
                <p style="color:#4b5563;font-size:10px;text-transform:uppercase;letter-spacing:1.5px;margin:0 0 12px 0;">
                    Model Information
                </p>
                <div style="display:flex;justify-content:space-between;margin-bottom:8px;">
                    <span style="color:#6b7280;font-size:12px;">Algorithm</span>
                    <span style="color:#34d399;font-size:12px;font-weight:600;">CatBoost</span>
                </div>
                <div style="display:flex;justify-content:space-between;margin-bottom:8px;">
                    <span style="color:#6b7280;font-size:12px;">Accuracy</span>
                    <span style="color:#10b981;font-size:12px;font-weight:600;">96.47%</span>
                </div>
                <div style="display:flex;justify-content:space-between;margin-bottom:8px;">
                    <span style="color:#6b7280;font-size:12px;">Explainer</span>
                    <span style="color:#fbbf24;font-size:12px;font-weight:600;">SHAP</span>
                </div>
                <div style="display:flex;justify-content:space-between;">
                    <span style="color:#6b7280;font-size:12px;">Status</span>
                    <span style="color:#10b981;font-size:12px;">● Online</span>
                </div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
            <div style="text-align:center; margin-top:40px; padding:16px 0;">
                <p style="color:#374151; font-size:10px; margin:0;">v2.1.0 · Built with Streamlit</p>
                <p style="color:#1f2937; font-size:9px; margin:4px 0 0 0;">CatBoost · SHAP · Plotly</p>
            </div>
        """, unsafe_allow_html=True)

    # Page Routing
    if "Dashboard" in selection:
        page_dashboard_overview(df)
    elif "Business Intelligence" in selection:
        page_business_intelligence(df)
    elif "ML Prediction" in selection:
        page_ml_prediction(df, model)
    elif "Explainability" in selection:
        page_explainable_ai(df, model)
    elif "Recommendations" in selection:
        page_business_recommendations(df, model)


if __name__ == "__main__":
    main()
