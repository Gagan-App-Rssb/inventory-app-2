"""
StockMaster - Inventory & Stock Management System
Main application entry point

Run: streamlit run app.py
"""

import streamlit as st
import logging
import sys
import os

# ── Path Setup (critical for Streamlit Cloud) ─────────────────────────────────
# Add the directory containing app.py to the front of sys.path so that
# all sub-packages (database, pages, auth, utils) are importable.
APP_DIR = os.path.dirname(os.path.abspath(__file__))
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)
os.chdir(APP_DIR)  # Also set working directory for SQLite file creation

# ── Logging ───────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

# ── Page Config (must be first Streamlit call) ────────────────────────────────
st.set_page_config(
    page_title="StockMaster – Inventory Management",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS – Light Professional Theme ─────────────────────────────────────
st.markdown("""
<style>
/* ── Global ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #f8fafc;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1e3a5f 0%, #1e4d8c 100%);
    border-right: none;
}
[data-testid="stSidebar"] .stMarkdown, 
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] .stRadio label {
    color: #e2e8f0 !important;
}
[data-testid="stSidebar"] .stRadio div[role="radiogroup"] label {
    color: #cbd5e1 !important;
    padding: 0.5rem 0.8rem;
    border-radius: 8px;
    transition: background 0.2s;
}
[data-testid="stSidebar"] .stRadio div[role="radiogroup"] label:hover {
    background: rgba(255,255,255,0.12);
}

/* ── Metrics ── */
[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 1rem 1.2rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}
[data-testid="stMetricLabel"] {
    font-size: 0.8rem !important;
    color: #64748b !important;
    font-weight: 500;
}
[data-testid="stMetricValue"] {
    font-size: 1.6rem !important;
    font-weight: 700 !important;
    color: #1e3a5f !important;
}

/* ── Buttons ── */
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #1e4d8c, #2563eb);
    border: none;
    border-radius: 8px;
    color: white;
    font-weight: 600;
    padding: 0.5rem 1.2rem;
    transition: all 0.2s;
    box-shadow: 0 2px 6px rgba(37,99,235,0.3);
}
.stButton > button[kind="primary"]:hover {
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(37,99,235,0.4);
}

/* ── DataFrames ── */
[data-testid="stDataFrame"] {
    border-radius: 10px;
    overflow: hidden;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.5rem;
    background: transparent;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px 8px 0 0;
    font-weight: 500;
    color: #64748b;
}
.stTabs [aria-selected="true"] {
    background: white !important;
    color: #1e4d8c !important;
    border-bottom: 2px solid #2563eb !important;
}

/* ── Forms ── */
.stForm {
    background: white;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.05);
}

/* ── Headers ── */
h1, h2, h3 {
    color: #1e3a5f !important;
    font-weight: 700 !important;
}

/* ── Info/Success/Error ── */
.stAlert {
    border-radius: 10px;
}

/* ── Divider ── */
hr {
    border-color: #e2e8f0;
}

/* ── Download Button ── */
.stDownloadButton > button {
    border-radius: 8px;
    font-weight: 500;
    border: 1px solid #cbd5e1;
}

/* ── Spinner ── */
.stSpinner {
    color: #2563eb;
}

/* ── Input Fields ── */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stTextArea > div > textarea,
.stSelectbox > div > div > div {
    border-radius: 8px !important;
    border-color: #cbd5e1 !important;
}
.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus {
    border-color: #2563eb !important;
    box-shadow: 0 0 0 2px rgba(37,99,235,0.15) !important;
}
</style>
""", unsafe_allow_html=True)


# ── Database Init ─────────────────────────────────────────────────────────────
@st.cache_resource
def initialize_database():
    """Initialize database once per session"""
    from database.db import init_db
    init_db()
    return True


initialize_database()

# ── Auth ──────────────────────────────────────────────────────────────────────
from auth.login import init_session, require_login, logout, get_current_user, is_admin
from auth.permissions import get_allowed_pages

init_session()
require_login()

# ── Sidebar Navigation ────────────────────────────────────────────────────────
user = get_current_user()
allowed_pages = get_allowed_pages(user)

with st.sidebar:
    # Logo & User Info
    st.markdown("""
    <div style="text-align:center; padding: 1rem 0 0.5rem;">
        <div style="font-size:2.2rem;">📦</div>
        <div style="font-size:1.1rem; font-weight:700; color:white; margin-top:0.3rem;">StockMaster</div>
        <div style="font-size:0.75rem; color:#93c5fd;">Inventory Management</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # User badge
    st.markdown(f"""
    <div style="background:rgba(255,255,255,0.12); border-radius:10px; padding:0.7rem 1rem; margin-bottom:1rem;">
        <div style="font-size:0.85rem; color:#93c5fd; font-weight:500;">👤 {user['full_name']}</div>
        <div style="font-size:0.75rem; color:#cbd5e1;">{"🛡️ Admin" if is_admin() else "👤 User"} · {user['username']}</div>
    </div>
    """, unsafe_allow_html=True)

    # Page icons map
    page_icons = {
        "Dashboard": "🏠",
        "Materials": "📦",
        "Transactions": "🔄",
        "Stock Balance": "📊",
        "Reports": "📑",
        "Upload Excel": "📤",
        "User Management": "👥",
        "Audit Logs": "📋",
    }

    # Navigation
    page_labels = [f"{page_icons.get(p, '•')} {p}" for p in allowed_pages]
    current_idx = 0
    if st.session_state.current_page in allowed_pages:
        current_idx = allowed_pages.index(st.session_state.current_page)

    selected_label = st.radio(
        "Navigation",
        page_labels,
        index=current_idx,
        label_visibility="collapsed",
    )
    selected_page = selected_label.split(" ", 1)[1]  # Strip icon
    st.session_state.current_page = selected_page

    st.markdown("---")

    # Logout
    if st.button("🚪 Logout", use_container_width=True):
        logout()
        st.rerun()

    # Footer
    st.markdown("""
    <div style="position:fixed; bottom:1rem; font-size:0.7rem; color:#64748b; text-align:center; width:100%;">
        StockMaster v1.0 · © 2024
    </div>
    """, unsafe_allow_html=True)


# ── Page Router ───────────────────────────────────────────────────────────────
from pages import dashboard, materials, transactions, stock, reports, uploads, users, audit

PAGE_MAP = {
    "Dashboard": dashboard.show,
    "Materials": materials.show,
    "Transactions": transactions.show,
    "Stock Balance": stock.show,
    "Reports": reports.show,
    "Upload Excel": uploads.show,
    "User Management": users.show,
    "Audit Logs": audit.show,
}

page_fn = PAGE_MAP.get(selected_page)
if page_fn:
    try:
        page_fn()
    except Exception as e:
        st.error(f"⚠️ An error occurred: {str(e)}")
        logger.exception(f"Error rendering page '{selected_page}': {e}")
else:
    st.error(f"Page '{selected_page}' not found.")
