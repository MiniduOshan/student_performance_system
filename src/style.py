import streamlit as st

def apply_custom_style():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');

        :root {
            --text-primary: #1e293b;
            --text-secondary: #52637a;
            --surface-main-start: #edf2f9;
            --surface-main-end: #dfe9f5;
            --surface-sidebar-start: #dde8f4;
            --surface-sidebar-end: #cedcee;
            --surface-card: rgba(233, 241, 250, 0.92);
            --border-soft: #bdd0e6;
        }

        html, body, [class*="css"]  {
            font-family: 'Outfit', sans-serif;
            color: var(--text-primary);
        }

        .main {
            background: linear-gradient(150deg, var(--surface-main-start) 0%, var(--surface-main-end) 100%);
            color: var(--text-primary);
        }

        .stApp {
            background: transparent;
        }

        [data-testid="stAppViewContainer"] {
            background: radial-gradient(circle at top right, rgba(148, 189, 230, 0.35), transparent 45%);
        }

        .block-container {
            background: rgba(244, 248, 253, 0.72);
            border: 1px solid var(--border-soft);
            border-radius: 22px;
            padding-top: 1.4rem;
            padding-bottom: 1.2rem;
            padding-left: 1.3rem;
            padding-right: 1.3rem;
        }

        /* Keep sidebar visible with a bright background */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, var(--surface-sidebar-start) 0%, var(--surface-sidebar-end) 100%);
            border-right: 1px solid var(--border-soft);
        }

        [data-testid="stSidebar"] * {
            color: var(--text-primary) !important;
        }

        /* Custom KPI Card */
        .kpi-card {
            background: var(--surface-card);
            border-radius: 20px;
            padding: 24px;
            border: 1px solid var(--border-soft);
            text-align: center;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            margin-bottom: 20px;
        }

        .kpi-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 20px rgba(31, 85, 138, 0.15);
            border: 1px solid #7eb2e7;
        }

        .kpi-label {
            font-size: 0.9rem;
            font-weight: 400;
            color: var(--text-secondary);
            margin-bottom: 8px;
        }

        .kpi-value {
            font-size: 1.8rem;
            font-weight: 700;
            background: linear-gradient(45deg, #1570ef 0%, #41b6ff 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        /* Titles and Headers */
        h1, h2, h3 {
            font-weight: 700 !important;
            letter-spacing: -0.5px;
        }
        
        .main-title {
            font-size: 3rem;
            font-weight: 800;
            background: linear-gradient(90deg, #0f3f72 0%, #2f84d6 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0px;
        }

        .subtitle {
            font-size: 1.2rem;
            color: var(--text-secondary);
            margin-bottom: 40px;
        }

        /* Buttons */
        .stButton>button {
            border-radius: 12px;
            background: linear-gradient(45deg, #2f84d6 0%, #61b8ff 100%);
            color: white;
            border: none;
            padding: 10px 24px;
            font-weight: 600;
            transition: all 0.3s ease;
        }

        .stButton>button:hover {
            transform: scale(1.05);
            box-shadow: 0 5px 15px rgba(47, 132, 214, 0.35);
        }

        /* Dataframe styling */
        .stDataFrame {
            background-color: rgba(234, 242, 250, 0.95);
            border-radius: 15px;
            border: 1px solid var(--border-soft);
        }

        /* Hide menu/footer only, keep header for sidebar controls */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}

    </style>
    """, unsafe_allow_html=True)

def kpi_card(label, value, icon=""):
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">{icon} {label}</div>
        <div class="kpi-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)
