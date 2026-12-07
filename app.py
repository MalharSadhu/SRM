import math
import requests
import pandas as pd
import numpy as np
import pydeck as pdk
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="THERMASHIELD ITC | Workplace Heat Risk Engine",
    page_icon="🌡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------------------------------------------------------
# HIGH-CONTRAST HTML / CSS (Tabs, Gradient Heading & Dropdowns Fixed)
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

    html, body, .stApp {
        font-family: 'Inter', sans-serif;
        color: #F8FAFC;
        background: radial-gradient(circle at top right, #17253B 0%, #0B1120 60%, #070B14 100%);
    }

    header[data-testid="stHeader"],
    div[data-testid="stDecoration"],
    div[data-testid="stToolbar"] {
        background: transparent !important;
        background-color: transparent !important;
        color: #F8FAFC !important;
    }
    header[data-testid="stHeader"] button,
    header[data-testid="stHeader"] a,
    header[data-testid="stHeader"] span,
    [data-testid="stToolbar"] button,
    [data-testid="stToolbar"] span {
        color: #F8FAFC !important;
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0F172A 0%, #090E1A 100%) !important;
        border-right: 1px solid rgba(148, 163, 184, 0.25);
    }
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] .stCaption {
        color: #F8FAFC !important;
    }

    .stMarkdown p, .stMarkdown li, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4,
    label[data-testid="stWidgetLabel"] p,
    div[data-testid="stCaptionContainer"] p {
        color: #F8FAFC !important;
        font-size: 0.94rem;
    }

    div[data-baseweb="select"] > div {
        background-color: #1E293B !important;
        border: 1px solid #475569 !important;
        color: #FFFFFF !important;
    }
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] div {
        color: #FFFFFF !important;
    }
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    ul[role="listbox"] {
        background-color: #1E293B !important;
        border: 1px solid #38BDF8 !important;
    }
    ul[role="listbox"] li,
    ul[role="listbox"] li span,
    ul[role="listbox"] li div {
        background-color: #1E293B !important;
        color: #FFFFFF !important;
    }
    ul[role="listbox"] li:hover,
    ul[role="listbox"] li[aria-selected="true"] {
        background-color: #0284C7 !important;
        color: #FFFFFF !important;
    }

    div[data-baseweb="input"] > div,
    input[type="text"],
    input[type="number"] {
        background-color: #1E293B !important;
        color: #FFFFFF !important;
        border-color: #475569 !important;
    }
    button[data-testid="stNumberInputStepUp"],
    button[data-testid="stNumberInputStepDown"] {
        background-color: #334155 !important;
        color: #FFFFFF !important;
    }

    .stButton > button {
        background: linear-gradient(135deg, #0284C7 0%, #0369A1 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid #38BDF8 !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        padding: 0.45rem 1rem !important;
        width: 100%;
    }
    .stButton > button p, .stButton > button span {
        color: #FFFFFF !important;
    }

    div[data-testid="stAlert"] {
        background-color: #1E293B !important;
        border: 1px solid #38BDF8 !important;
        border-left: 5px solid #38BDF8 !important;
        border-radius: 10px !important;
    }
    div[data-testid="stAlert"] p,
    div[data-testid="stAlert"] strong,
    div[data-testid="stAlert"] em {
        color: #F8FAFC !important;
        font-size: 0.92rem !important;
    }

    /* High-Contrast Tabs (Force full opacity & bright text on all tabs) */
    div[data-baseweb="tab-list"] {
        gap: 10px !important;
        background-color: transparent !important;
        border-bottom: 1px solid rgba(148, 163, 184, 0.3) !important;
        padding-bottom: 8px !important;
        flex-wrap: wrap !important;
    }
    div[data-baseweb="tab-highlight"] {
        display: none !important;
    }
    button[data-baseweb="tab"],
    [data-testid="stTab"] button {
        background-color: #1E293B !important;
        border: 1px solid #64748B !important;
        border-radius: 8px !important;
        padding: 8px 14px !important;
        opacity: 1 !important;
    }
    button[data-baseweb="tab"] *,
    [data-testid="stTab"] button * {
        color: #F8FAFC !important;
        opacity: 1 !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
    }
    button[data-baseweb="tab"][aria-selected="true"],
    [data-testid="stTab"] button[aria-selected="true"] {
        background: linear-gradient(135deg, #0284C7 0%, #4F46E5 100%) !important;
        border: 1px solid #7DD3FC !important;
        opacity: 1 !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] *,
    [data-testid="stTab"] button[aria-selected="true"] * {
        color: #FFFFFF !important;
        opacity: 1 !important;
        font-weight: 700 !important;
    }

    .hero-banner {
        background: linear-gradient(135deg, rgba(15, 23, 42, 0.98) 0%, rgba(30, 41, 59, 0.95) 100%);
        border: 1px solid rgba(56, 189, 248, 0.4);
        border-left: 6px solid #38BDF8;
        border-radius: 14px;
        padding: 22px 26px;
        margin-bottom: 16px;
    }
    .hero-kicker {
        font-size: 0.82rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #38BDF8;
        margin-bottom: 8px;
    }
    .hero-title {
        font-size: 1.85rem;
        font-weight: 800;
        background: linear-gradient(90deg, #38BDF8 0%, #C084FC 50%, #FBBF24 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0 0 10px 0;
        line-height: 1.2;
    }
    .hero-sub {
        font-size: 0.95rem;
        color: #F1F5F9;
        margin: 0;
        line-height: 1.55;
    }

    .kpi-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 14px;
        margin-bottom: 18px;
    }
    @media (max-width: 1100px) {
        .kpi-grid { grid-template-columns: repeat(2, 1fr); }
    }
    .kpi-card {
        background: #0F172A;
        border: 1px solid rgba(148, 163, 184, 0.3);
        border-radius: 12px;
        padding: 16px 18px;
    }
    .kpi-label {
        font-size: 0.82rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #CBD5E1;
        margin-bottom: 6px;
        font-weight: 600;
    }
    .kpi-value {
        font-size: 1.55rem;
        font-weight: 700;
        color: #FFFFFF;
        font-variant-numeric: tabular-nums;
    }
    .kpi-foot {
        font-size: 0.86rem;
        color: #E2E8F0;
        margin-top: 8px;
        line-height: 1.4;
    }

    .badge {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
    }
    .badge-low { background: rgba(16, 185, 129, 0.25); color: #6EE7B7; border: 1px solid #10B981; }
    .badge-mod { background: rgba(245, 158, 11, 0.25); color: #FDE047; border: 1px solid #F59E0B; }
    .badge-high { background: rgba(249, 115, 22, 0.28); color: #FDBA74; border: 1px solid #F97316; }
    .badge-crit { background: rgba(239, 68, 68, 0.3); color: #FCA5A5; border: 1px solid #EF4444; }

    .glass-card {
        background: #0F172A;
        border: 1px solid rgba(148, 163, 184, 0.28);
        border-radius: 12px;
        padding: 18px 20px;
        margin-bottom: 14px;
    }
    .card-title {
        font-size: 1.06rem;
        font-weight: 700;
        color: #FFFFFF;
        margin-bottom: 8px;
    }
    .card-copy {
        font-size: 0.92rem;
        color: #F1F5F9;
        line-height: 1.55;
    }
    .formula-box {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.85rem;
        background: #060B14;
        border: 1px solid rgba(56, 189, 248, 0.4);
        border-left: 4px solid #38BDF8;
        color: #E0F2FE;
        padding: 10px 14px;
        border-radius: 8px;
        margin-top: 10px;
        line-height: 1.55;
        overflow-x: auto;
    }

    .input-zone-banner {
        background: #1E293B;
        border: 1px solid #F59E0B;
        border-left: 5px solid #F59E0B;
        border-radius: 10px;
        padding: 12px 16px;
        margin-bottom: 14px;
        font-size: 0.93rem;
        color: #FEF08A;
    }

    .report-link {
        display: block;
        background: #1E293B;
        border: 1px solid rgba(148, 163, 184, 0.3);
        border-radius: 8px;
        padding: 10px 12px;
        margin-bottom: 8px;
        text-decoration: none !important;
        color: #FFFFFF !important;
        font-size: 0.88rem;
        line-height: 1.4;
    }
    .report-link:hover {
        border-color: #38BDF8;
        background: #283548;
    }
    .page-pill {
        display: inline-block;
        background: rgba(56, 189, 248, 0.25);
        color: #7DD3FC;
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 0.78rem;
        font-weight: 700;
        margin-top: 4px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# DISCLOSURE-AWARE COMPANY CONFIGURATIONS (2 Tier-1 + 2 Tier-2)
# -----------------------------------------------------------------------------
COMPANIES = {
    "ITC Limited (Tier 1 · Multi-Sector Conglomerate)": {
        "short_name": "ITC Limited",
        "tier_badge": "Tier 1 · Multi-Sector Conglomerate",
        "disclosure_level": "Full Standalone Sustainability Report + Consolidated BRSR + ESG Fact Book (2026)",
        "disclosed_vs_modeled": (
            "Disclosed: Operating segments, plant locations, consolidated BRSR Principle 3 workforce/OHS & climate/water disclosures. "
            "Modeled via Live API + Assumptions: Real-time shift Heat Index, process-heat adders, and rupee shift loss."
        ),
        "default_headcount": 250,
        "default_wage": 210,
        "reports": [
            {
                "title": "ITC Sustainability Report 2026 (Direct PDF)",
                "page": "PDF Page 6 · Climate & OHS",
                "url": "https://itcportal.com/content/dam/itc-corporate/pdfs/sustainability-report/itc-sustainability-report-2026.pdf#page=6",
            },
            {
                "title": "ITC Report & Accounts 2026 (Direct PDF)",
                "page": "PDF Page 6 · Segment Footprint",
                "url": "https://itcportal.com/content/dam/itc-corporate/open-pdfs/report-and-accounts/ITC-Report-and-Accounts-2026.pdf#page=6",
            },
            {
                "title": "ITC Consolidated BRSR 2026 (Direct PDF)",
                "page": "PDF Page 1 · Core BRSR",
                "url": "https://itcportal.com/content/dam/itc-corporate/investors/annual-report-2026/itc-r-and-a-brsr-2026.pdf#page=1",
            },
            {
                "title": "ITC ESG Fact Book 2026 (Direct PDF)",
                "page": "PDF Page 2 · Sustainability 2.0",
                "url": "https://itcportal.com/content/dam/itc-corporate/pdfs/itc-publications/itc-esg-factbook-2026.pdf#page=2",
            },
        ],
        "risk_labels": {
            "p1": "ICML & Paperboard Boiler/Thermal Load",
            "p2": "Agri / e-Choupal & Leaf Tobacco Field Heat",
            "p3": "Water-Stressed Unit Cooling & Grid Strain",
            "t1": "Consolidated BRSR & TPM Worker Parity",
            "t2": "Solar-Adiabatic Cooling & Net-Zero Capex",
            "t3": "Multi-Shift FMCG Line Productivity Drag",
        },
        "segments": {
            "FMCG — Foods, Personal Care & Matches/Agarbatti": {
                "default_city": "Haridwar",
                "phys_mult": 1.15,
                "trans_mult": 1.24,
                "cooling_vuln": 0.72,
                "process_heat_c": 2.5,
                "t_bases": (64.0, 58.0, 62.0),
            },
            "Paperboards & Specialty Papers": {
                "default_city": "Bhadrachalam",
                "phys_mult": 1.32,
                "trans_mult": 1.16,
                "cooling_vuln": 0.82,
                "process_heat_c": 4.2,
                "t_bases": (58.0, 67.0, 55.0),
            },
            "Packaging & Printing": {
                "default_city": "Chennai",
                "phys_mult": 1.12,
                "trans_mult": 1.10,
                "cooling_vuln": 0.65,
                "process_heat_c": 2.0,
                "t_bases": (53.0, 55.0, 51.0),
            },
            "Agri Business & Leaf Tobacco": {
                "default_city": "Guntur",
                "phys_mult": 1.36,
                "trans_mult": 1.22,
                "cooling_vuln": 0.85,
                "process_heat_c": 3.5,
                "t_bases": (61.0, 60.0, 66.0),
            },
            "IT Services & Hospitality Facilities": {
                "default_city": "Bengaluru",
                "phys_mult": 0.80,
                "trans_mult": 0.94,
                "cooling_vuln": 0.44,
                "process_heat_c": 0.4,
                "t_bases": (45.0, 48.0, 50.0),
            },
        },
    },
    "Tata Consumer Products Ltd (Tier 1 · Multi-Sector Conglomerate)": {
        "short_name": "Tata Consumer Products",
        "tier_badge": "Tier 1 · Multi-Sector Conglomerate",
        "disclosure_level": "Standalone Sustainability Report + BRSR Core Assurance (FY 2025–26)",
        "disclosed_vs_modeled": (
            "Disclosed: Tea/coffee estate footprints, packaged food plants, and BRSR Core safety/energy indicators. "
            "Modeled via Live API + Assumptions: Shift-level Heat Index, radiant estate load, and rupee productivity drag."
        ),
        "default_headcount": 220,
        "default_wage": 205,
        "reports": [
            {
                "title": "Tata Consumer Sustainability Report FY 2025–26 (PDF)",
                "page": "PDF Page 4 · Safety & Climate",
                "url": "https://www.tataconsumer.com/sites/g/files/gfwrlq316/files/2026-08/Tata_Consumer_Products_Sustainability_Report_2025_26.pdf#page=4",
            },
            {
                "title": "Tata Consumer BRSR FY 2025–26 (Direct PDF)",
                "page": "PDF Page 1 · BRSR Core",
                "url": "https://www.tataconsumer.com/sites/g/files/gfwrlq316/files/2026-05/BUSINESS_RESPONSIBILITY_AND_SUSTAINABILITY_REPORT_FY%202025_26.pdf#page=1",
            },
        ],
        "risk_labels": {
            "p1": "Assam / Nilgiri Tea & Coffee Estate Heat Stress",
            "p2": "Packaged Foods & Roasting Line Thermal Load",
            "p3": "Cold-Chain & Ambient Warehouse Cooling Strain",
            "t1": "Estate & Smallholder Fair-Work BRSR Compliance",
            "t2": "Plantation Shade & Cold-Storage Retrofit Capex",
            "t3": "Harvest Plucking & Packaging Throughput Drag",
        },
        "segments": {
            "India Beverages — Tea & Coffee Plantations / Blending": {
                "default_city": "Jorhat",
                "phys_mult": 1.24,
                "trans_mult": 1.28,
                "cooling_vuln": 0.74,
                "process_heat_c": 2.8,
                "t_bases": (66.0, 62.0, 64.0),
            },
            "India Foods — Salt, Pulses & Spices Processing": {
                "default_city": "Mithapur",
                "phys_mult": 1.30,
                "trans_mult": 1.18,
                "cooling_vuln": 0.79,
                "process_heat_c": 3.6,
                "t_bases": (59.0, 61.0, 58.0),
            },
            "Ready-to-Drink & Packaging Units": {
                "default_city": "Sri City",
                "phys_mult": 1.18,
                "trans_mult": 1.14,
                "cooling_vuln": 0.68,
                "process_heat_c": 2.2,
                "t_bases": (55.0, 57.0, 54.0),
            },
            "Supply Warehousing & Corporate Offices": {
                "default_city": "Mumbai",
                "phys_mult": 0.92,
                "trans_mult": 1.00,
                "cooling_vuln": 0.52,
                "process_heat_c": 1.0,
                "t_bases": (49.0, 50.0, 52.0),
            },
        },
    },
    "Divgi TorqTransfer Systems Ltd (Tier 2 · Single Sector: Auto Drivetrain Mfg)": {
        "short_name": "Divgi-TTS",
        "tier_badge": "Tier 2 · Single-Sector Manufacturer (Auto Components)",
        "disclosure_level": "Annual Report with Embedded BRSR Section (No Standalone Sustainability Report)",
        "disclosed_vs_modeled": (
            "Disclosed: Single reportable segment (Auto Components & Parts), plant locations (Pune/Shirwal/Sirsi), and Annual Report BRSR section. "
            "Modeled via Live API + Assumptions: Furnace/machining heat adder, shift headcount, and OEM delay cost."
        ),
        "default_headcount": 95,
        "default_wage": 240,
        "reports": [
            {
                "title": "Divgi-TTS Annual Report & Embedded BRSR (BSE PDF)",
                "page": "PDF Page 127 · BRSR Section",
                "url": "https://www.bseindia.com/xml-data/corpfiling/AttachHis/cc55b4f6-f78c-4f65-933f-1752c98e0e67.pdf#page=127",
            },
            {
                "title": "Divgi-TTS Annual Reports Archive (FY 2025–26)",
                "page": "Company Portal",
                "url": "https://divgi-tts.com/annual-reports/",
            },
        ],
        "risk_labels": {
            "p1": "Heat-Treatment Furnace & Machining Bay Load",
            "p2": "Shirwal / Bhosari Summer Shop-Floor Exertion",
            "p3": "Captive DG / Grid Power-Cut Cooling Vulnerability",
            "t1": "OEM Just-in-Time Delivery SLA Penalty Exposure",
            "t2": "Mid-Cap HVAC & Spot-Cooling Capex Constraint",
            "t3": "Skilled Machinist Heat Fatigue & Retention Risk",
        },
        "segments": {
            "Single Sector: Auto Drivetrain & Heat-Treatment — Shirwal / Bhosari (Pune)": {
                "default_city": "Pune",
                "phys_mult": 1.34,
                "trans_mult": 1.30,
                "cooling_vuln": 0.84,
                "process_heat_c": 4.5,
                "t_bases": (56.0, 74.0, 63.0),
            },
            "Single Sector: Precision Synchronizer & Component Line — Sirsi": {
                "default_city": "Hubballi",
                "phys_mult": 1.24,
                "trans_mult": 1.22,
                "cooling_vuln": 0.78,
                "process_heat_c": 3.6,
                "t_bases": (53.0, 69.0, 59.0),
            },
        },
    },
    "Rupa & Company Ltd (Tier 2 · Single Sector: Apparel & Knitwear Mfg)": {
        "short_name": "Rupa & Company",
        "tier_badge": "Tier 2 · Single-Sector Manufacturer (Apparel & Knitwear)",
        "disclosure_level": "Standalone BRSR PDF + Annual Report (No Separate Climate/TCFD Report)",
        "disclosed_vs_modeled": (
            "Disclosed: Single core apparel/knitwear business, manufacturing hubs (Kolkata/Tirupur), and FY 2025–26 BRSR PDF. "
            "Modeled via Live API + Assumptions: Dyeing/steam-press heat load, piece-rate output drag, and cooling retrofit cost."
        ),
        "default_headcount": 110,
        "default_wage": 165,
        "reports": [
            {
                "title": "Rupa & Company BRSR FY 2025–26 (Direct PDF)",
                "page": "PDF Page 1 · Direct BRSR",
                "url": "https://rupa.co.in/livesite/wp-content/uploads/2025/Business_Responsibility_and_Sustainability_Report_2025-26.pdf#page=1",
            },
            {
                "title": "Rupa & Company BRSR Waste & Resource Note (Direct PDF)",
                "page": "PDF Page 29 · Resource Ops",
                "url": "https://rupa.co.in/livesite/wp-content/uploads/2025/Business_Responsibility_and_Sustainability_Report_2025-26.pdf#page=29",
            },
        ],
        "risk_labels": {
            "p1": "Dyeing, Steam-Pressing & Boiler Room Heat Load",
            "p2": "High-Density Cutting & Stitching Floor Humidity",
            "p3": "Kolkata / Tirupur Peak Summer Ventilation Strain",
            "t1": "Apparel Buyer Social-Audit & Heat-Safety Rules",
            "t2": "Low-Margin Evaporative Cooling Retrofit Burden",
            "t3": "Piece-Rate Garment Output & Absenteeism Drag",
        },
        "segments": {
            "Single Sector: Apparel & Knitwear Mfg — Kolkata / Domjur Hub": {
                "default_city": "Kolkata",
                "phys_mult": 1.28,
                "trans_mult": 1.32,
                "cooling_vuln": 0.82,
                "process_heat_c": 3.1,
                "t_bases": (60.0, 72.0, 65.0),
            },
            "Single Sector: Knitwear & Dyeing Ops — Tiruppur Hub": {
                "default_city": "Tiruppur",
                "phys_mult": 1.30,
                "trans_mult": 1.28,
                "cooling_vuln": 0.78,
                "process_heat_c": 3.3,
                "t_bases": (59.0, 68.0, 63.0),
            },
        },
    },
}

SHIFT_PROFILES = {
    "Day Peak Shift (10:00–18:00) — Shop-Floor & Line Ops": {
        "metabolic_factor": 1.20,
        "radiant_c": 2.0,
        "unacclimatized_share": 0.25,
        "base_loss_rate": 0.14,
    },
    "Day Peak Shift (10:00–18:00) — Warehouse & Logistics": {
        "metabolic_factor": 1.35,
        "radiant_c": 3.5,
        "unacclimatized_share": 0.35,
        "base_loss_rate": 0.18,
    },
    "Daytime Outdoor / Yard & Field Operations": {
        "metabolic_factor": 1.45,
        "radiant_c": 5.0,
        "unacclimatized_share": 0.45,
        "base_loss_rate": 0.22,
    },
    "Night / Off-Peak Shift (22:00–06:00) — Shift Operations": {
        "metabolic_factor": 1.05,
        "radiant_c": 0.5,
        "unacclimatized_share": 0.20,
        "base_loss_rate": 0.06,
    },
}

# -----------------------------------------------------------------------------
# LIVE HTTP API FETCHERS
# -----------------------------------------------------------------------------
@st.cache_data(ttl=900, show_spinner=False)
def get_live_weather(city_name: str):
    geo_endpoint = "https://nominatim.openstreetmap.org/search"
    wx_endpoint = "https://api.open-meteo.com/v1/forecast"
    fallback = {
        "city": city_name,
        "lat": 18.5204,
        "lon": 73.8567,
        "temp_c": 38.0,
        "humidity": 50.0,
        "tmax_7d": 40.5,
        "live_ok": False,
        "http_status": 0,
        "geo_url": geo_endpoint,
        "wx_url": wx_endpoint,
        "raw_geo_json": {"status": "offline_fallback"},
        "raw_wx_json": {"status": "offline_fallback", "current": {"temperature_2m": 38.0, "relative_humidity_2m": 50.0}},
        "status_msg": "Offline fallback values used (API unreachable)",
    }
    try:
        geo_params = {"q": f"{city_name}, India", "format": "json", "limit": 1}
        geo_resp = requests.get(
            geo_endpoint,
            params=geo_params,
            headers={"User-Agent": "THERMASHIELD-ITC/2.3"},
            timeout=6,
        )
        geo_data = geo_resp.json()
        if not geo_data:
            return fallback

        lat = float(geo_data[0]["lat"])
        lon = float(geo_data[0]["lon"])
        place = geo_data[0]["display_name"].split(",")[0]

        wx_params = {
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature",
            "daily": "temperature_2m_max",
            "past_days": 7,
            "forecast_days": 3,
        }
        wx_resp = requests.get(wx_endpoint, params=wx_params, timeout=6)
        wx = wx_resp.json()

        curr = wx.get("current", {})
        tmax_list = wx.get("daily", {}).get("temperature_2m_max", [])
        return {
            "city": place,
            "lat": lat,
            "lon": lon,
            "temp_c": float(curr.get("temperature_2m", 35.0)),
            "humidity": float(curr.get("relative_humidity_2m", 55.0)),
            "tmax_7d": float(np.nanmax(tmax_list)) if tmax_list else float(curr.get("temperature_2m", 35.0)),
            "live_ok": True,
            "http_status": wx_resp.status_code,
            "geo_url": geo_resp.url,
            "wx_url": wx_resp.url,
            "raw_geo_json": geo_data[0],
            "raw_wx_json": wx,
            "status_msg": f"HTTP {wx_resp.status_code} OK · Live Open-Meteo API ({lat:.2f}°N, {lon:.2f}°E)",
        }
    except Exception as exc:
        fallback["status_msg"] = f"Fallback used ({type(exc).__name__})"
        return fallback


def compute_heat_index(temp_c: float, rh: float) -> tuple[float, float]:
    t_f = (temp_c * 9.0 / 5.0) + 32.0
    hi_simple = 0.5 * (t_f + 61.0 + ((t_f - 68.0) * 1.2) + (rh * 0.094))
    if (hi_simple + t_f) / 2.0 < 80.0:
        hi_f = (hi_simple + t_f) / 2.0
    else:
        hi_f = (
            -42.379
            + 2.04901523 * t_f
            + 10.14333127 * rh
            - 0.22475541 * t_f * rh
            - 0.00683783 * (t_f ** 2)
            - 0.05481717 * (rh ** 2)
            + 0.00122874 * (t_f ** 2) * rh
            + 0.00085282 * t_f * (rh ** 2)
            - 0.00000199 * (t_f ** 2) * (rh ** 2)
        )
        if rh < 13.0 and 80.0 <= t_f <= 112.0:
            hi_f -= ((13.0 - rh) / 4.0) * math.sqrt((17.0 - abs(t_f - 95.0)) / 17.0)
        elif rh > 85.0 and 80.0 <= t_f <= 87.0:
            hi_f += ((rh - 85.0) / 10.0) * ((87.0 - t_f) / 5.0)
    hi_c = (hi_f - 32.0) * 5.0 / 9.0
    return round(hi_c, 2), round(hi_f, 1)


def get_niosh_band(hi_f: float):
    if hi_f < 91.0:
        return "Lower Risk (<91°F)", "badge-low", "45m work / 15m rest per hr", "Hydration every 20 min, shade access, heat awareness.", 0.50
    elif hi_f < 103.0:
        return "Moderate Risk (91–102°F)", "badge-mod", "40m work / 20m rest per hr", "Mandatory cool water breaks, spot fans/ventilation, acclimatization check.", 0.90
    elif hi_f <= 115.0:
        return "High Risk (103–115°F)", "badge-high", "30m work / 30m rest per hr", "Shift heavy tasks to cooler hours, active cooling/mist controls, close supervisor watch.", 1.35
    else:
        return "Very High / Extreme (>115°F)", "badge-crit", "15m work / 45m rest (or stop uncooled work)", "Stop-work for uncooled high-exertion tasks, emergency response standby, shift rotation.", 1.85


# -----------------------------------------------------------------------------
# DYNAMIC COMPANY SELECTION
# -----------------------------------------------------------------------------
company_key = st.selectbox("🏢 Select Company (2 Multi-Sector Conglomerates + 2 Single-Sector Manufacturers)", list(COMPANIES.keys()))
comp = COMPANIES[company_key]
comp_segments = comp["segments"]
seg_names = list(comp_segments.keys())

if "active_segment" not in st.session_state or st.session_state["active_segment"] not in seg_names:
    st.session_state["active_segment"] = seg_names[0]

if st.session_state.get("last_company") != company_key:
    st.session_state["last_company"] = company_key
    st.session_state["active_segment"] = seg_names[0]
    st.session_state["headcount_val"] = comp["default_headcount"]
    st.session_state["wage_val"] = comp["default_wage"]
    st.session_state["city_val"] = comp_segments[seg_names[0]]["default_city"]

# -----------------------------------------------------------------------------
# SIDEBAR
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        f"""
        <div style="padding:12px 14px;background:rgba(56,189,248,0.14);border:1px solid rgba(56,189,248,0.5);border-radius:12px;margin-bottom:14px;">
            <div style="font-size:0.78rem;font-weight:700;color:#7DD3FC;text-transform:uppercase;">THERMASHIELD ITC · Active Entity</div>
            <div style="font-size:1.25rem;font-weight:700;color:#FFFFFF;margin-top:2px;">{comp['short_name']}</div>
            <div style="font-size:0.84rem;color:#F1F5F9;margin-top:4px;">{comp['tier_badge']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(f"### 📄 {comp['short_name']} Direct PDF Links")
    st.caption(comp["disclosure_level"])
    for r in comp["reports"]:
        st.markdown(
            f"""
            <a class="report-link" href="{r['url']}" target="_blank">
                <div><strong>{r['title']}</strong></div>
                <span class="page-pill">{r['page']}</span>
            </a>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.markdown("### 🎛️ Scenario & Forecast Horizon")
    scenario = st.selectbox(
        "Heat Scenario Switch",
        [
            "Current Baseline",
            "2026 Peak Heatwave (+4.5°C)",
            "Grid Power-Cut + Cooling Strain (+6.0°C)",
            "Cooling & Shift Controls Applied (-3.5°C)",
        ],
    )
    horizon_yrs = st.slider("Forecast Horizon (Years from 2026)", 0, 10, 5)

# -----------------------------------------------------------------------------
# GRADIENT TOOL HEADING & DISCLOSURE SCOPE
# -----------------------------------------------------------------------------
st.markdown(
    f"""
    <div class="hero-banner">
        <div class="hero-kicker">Sustainable Risk Management (26MM502E) · Challenge 4 · {comp['tier_badge']}</div>
        <div class="hero-title">THERMASHIELD ITC — Workplace Heat & Shift Continuity Engine</div>
        <p class="hero-sub">
            <strong>Active Company: {comp['short_name']}</strong> · {comp['disclosed_vs_modeled']}
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# COLOR-CODED USER INPUTS
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="input-zone-banner">
        <strong>🟡 Color-Coded Inputs (Editable):</strong> Switching Company updates the disclosure mode, company-specific Physical & Transitional risk categories, segments, PDF links, and defaults.
    </div>
    """,
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns([1.3, 1.3, 1.1])
with c1:
    segment = st.selectbox("Business Segment / Plant Unit", seg_names, key="active_segment")
    seg = comp_segments[segment]
    if st.session_state.get("last_segment") != segment:
        st.session_state["last_segment"] = segment
        st.session_state["city_val"] = seg["default_city"]
    city = st.text_input("Facility / Hub Location", key="city_val")

wx = get_live_weather(city)

with c2:
    shift_name = st.selectbox("Shift & Job Type Profile", list(SHIFT_PROFILES.keys()))
    sh = SHIFT_PROFILES[shift_name]
    st.markdown("<div style='height:6px;'></div>", unsafe_allow_html=True)
    sync_live = st.button("🔄 Refresh Live Open-Meteo Data")
    if sync_live:
        get_live_weather.clear()
        wx = get_live_weather(city)

with c3:
    headcount = st.number_input("Shift Workers (Headcount)", min_value=10, max_value=5000, step=10, key="headcount_val")
    wage_inr = st.number_input("Loaded Cost per Worker-Hour (₹)", min_value=50, max_value=2000, step=10, key="wage_val")

scen_delta_c = 0.0
scen_cooling_add = 0.0
if "Peak Heatwave" in scenario:
    scen_delta_c = 4.5
elif "Grid Power-Cut" in scenario:
    scen_delta_c = 6.0
    scen_cooling_add = 20.0
elif "Controls Applied" in scenario:
    scen_delta_c = -3.5
    scen_cooling_add = -18.0

w1, w2, w3 = st.columns(3)
with w1:
    temp_c = st.number_input(
        "Ambient Temperature (°C)",
        min_value=10.0,
        max_value=52.0,
        value=round(min(52.0, max(10.0, wx["temp_c"] + scen_delta_c)), 1),
        step=0.5,
    )
with w2:
    rh = st.number_input(
        "Relative Humidity (%)",
        min_value=5.0,
        max_value=100.0,
        value=round(wx["humidity"], 1),
        step=1.0,
    )
with w3:
    heat_days = st.number_input(
        "High-Heat Shift Days / Year",
        min_value=5,
        max_value=240,
        value=75,
        step=5,
    )

st.info(
    f"**Live Telemetry Status:** {wx['status_msg']} · Raw Open-Meteo Reading: **{wx['temp_c']:.1f}°C**, **{wx['humidity']:.0f}% RH**, 7-Day Max **{wx['tmax_7d']:.1f}°C**."
)

# -----------------------------------------------------------------------------
# CORE WORKPLACE HEAT CALCULATIONS (COMPANY-SPECIFIC DRIVERS)
# -----------------------------------------------------------------------------
eff_temp_c = round(temp_c + seg["process_heat_c"] + sh["radiant_c"], 2)
hi_c, hi_f = compute_heat_index(eff_temp_c, rh)
niosh_label, badge_cls, work_rest, controls, loss_mult = get_niosh_band(hi_f)

d1_heat_load = round(min(100.0, max(0.0, ((hi_c - 24.0) / 28.0) * 100.0)), 1)
d2_workload = round(min(100.0, (0.65 * d1_heat_load + 35.0) * (sh["metabolic_factor"] / 1.35)), 1)
d3_cooling_power = round(min(100.0, max(5.0, seg["cooling_vuln"] * 75.0 + 0.25 * d1_heat_load + scen_cooling_add)), 1)
d4_workforce_heat = round(min(100.0, sh["unacclimatized_share"] * 110.0 + 0.45 * d1_heat_load), 1)

lost_hrs_worker_day = round(8.0 * sh["base_loss_rate"] * loss_mult, 2)
lost_hrs_year = int(round(lost_hrs_worker_day * headcount * heat_days, 0))
lost_cost_inr = lost_hrs_year * wage_inr
lost_cost_lakhs = round(lost_cost_inr / 100000.0, 2)
d5_prod_compliance = round(min(100.0, (lost_hrs_worker_day / 3.0) * 100.0), 1)

phys_1 = round(min(100.0, (0.65 * d1_heat_load + 35.0 * (seg["process_heat_c"] / 4.5)) * (seg["phys_mult"] / 1.2)), 1)
phys_2 = round(min(100.0, d2_workload * (seg["phys_mult"] / 1.15)), 1)
phys_3 = round(min(100.0, d3_cooling_power * (seg["phys_mult"] / 1.15)), 1)
physical_heat_score = round((0.40 * phys_1 + 0.35 * phys_2 + 0.25 * phys_3), 1)

tb1, tb2, tb3 = seg["t_bases"]
trans_1 = round(min(100.0, tb1 * (0.65 + 0.0045 * d4_workforce_heat) * (seg["trans_mult"] / 1.15)), 1)
trans_2 = round(min(100.0, tb2 * (0.65 + 0.0045 * d3_cooling_power) * (seg["trans_mult"] / 1.15)), 1)
trans_3 = round(min(100.0, tb3 * (0.65 + 0.0045 * d5_prod_compliance) * (seg["trans_mult"] / 1.15)), 1)
transitional_heat_score = round((0.35 * trans_1 + 0.35 * trans_2 + 0.30 * trans_3), 1)

composite_heat_score = round(0.58 * physical_heat_score + 0.42 * transitional_heat_score, 1)
beta_yr = round(0.018 + 0.006 * (seg["phys_mult"] - 1.0), 4)
forecast_heat_score = round(min(100.0, composite_heat_score * ((1.0 + beta_yr) ** horizon_yrs)), 1)
forecast_hi_c = round(hi_c + 0.28 * horizon_yrs, 1)

osha_niosh_payload = {
    "engine": "THERMASHIELD ITC",
    "company": comp["short_name"],
    "disclosure_scope": comp["disclosure_level"],
    "facility_city": wx["city"],
    "segment": segment,
    "shift_profile": shift_name,
    "inputs": {
        "ambient_temp_c": temp_c,
        "process_heat_adder_c": seg["process_heat_c"],
        "radiant_shift_adder_c": sh["radiant_c"],
        "effective_temp_c": eff_temp_c,
        "relative_humidity_pct": rh,
    },
    "outputs": {
        "heat_index_c": hi_c,
        "heat_index_f": hi_f,
        "osha_niosh_risk_band": niosh_label,
        "recommended_work_rest_schedule": work_rest,
        "estimated_lost_hours_per_year": lost_hrs_year,
        "estimated_annual_cost_inr": lost_cost_inr,
    },
}

# -----------------------------------------------------------------------------
# TOP KPI STRIP
# -----------------------------------------------------------------------------
st.markdown(
    f"""
    <div class="kpi-grid">
        <div class="kpi-card">
            <div class="kpi-label">Effective Heat Index</div>
            <div class="kpi-value">{hi_c:.1f} °C ({hi_f:.0f} °F)</div>
            <div class="kpi-foot"><span class="badge {badge_cls}">{niosh_label}</span></div>
        </div>
        <div class="kpi-card">
            <div class="kpi-label">Composite Heat Risk</div>
            <div class="kpi-value">{composite_heat_score:.1f} / 100</div>
            <div class="kpi-foot">Physical: <strong>{physical_heat_score}</strong> · Transitional: <strong>{transitional_heat_score}</strong></div>
        </div>
        <div class="kpi-card">
            <div class="kpi-label">Forecast Heat Risk ({2026 + horizon_yrs})</div>
            <div class="kpi-value">{forecast_heat_score:.1f} / 100</div>
            <div class="kpi-foot">Est. Heat Index: <strong>{forecast_hi_c:.1f} °C</strong> (β = {beta_yr:.4f})</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-label">Annual Shift Heat Cost</div>
            <div class="kpi-value">₹ {lost_cost_lakhs:.2f} L</div>
            <div class="kpi-foot">{lost_hrs_year:,} lost hrs/yr ({lost_hrs_worker_day} hrs/worker/day)</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# INTERACTIVE MAP
# -----------------------------------------------------------------------------
st.markdown(f"### 🗺️ {comp['short_name']} Location Heat-Stress Map ({wx['city']})")
map_df = pd.DataFrame(
    [
        {
            "city": wx["city"],
            "lat": wx["lat"],
            "lon": wx["lon"],
            "heat_index_c": hi_c,
            "risk_score": composite_heat_score,
            "radius_m": 2500 + int(composite_heat_score * 80),
        }
    ]
)
layer_circle = pdk.Layer(
    "ScatterplotLayer",
    data=map_df,
    get_position="[lon, lat]",
    get_radius="radius_m",
    get_fill_color="[249, 115, 22, 105]",
    get_line_color="[255, 255, 255, 230]",
    line_width_min_pixels=2,
    pickable=True,
)
view_state = pdk.ViewState(latitude=wx["lat"], longitude=wx["lon"], zoom=9, pitch=25)
st.pydeck_chart(
    pdk.Deck(
        map_style="https://basemaps.cartocdn.com/gl/dark-matter-gl-style/style.json",
        initial_view_state=view_state,
        layers=[layer_circle],
        tooltip={"text": "{city}\nHeat Index: {heat_index_c}°C\nHeat Risk: {risk_score}/100"},
    )
)

# -----------------------------------------------------------------------------
# TABS
# -----------------------------------------------------------------------------
t1, t2, t3, t4, t5 = st.tabs(
    [
        "📊 1. Company Heat Breakdown & Forecast",
        "🧮 2. Heat Formulas & 5 Dimensions",
        "🔀 3. Flowchart Gatekeeper & KRIs",
        "📡 4. Live HTTP API & JSON Payloads",
        "📘 5. Read-Me, Assumptions & Limits",
    ]
)

with t1:
    col_a, col_b = st.columns(2)
    rl = comp["risk_labels"]

    with col_a:
        st.markdown(
            f"""
            <div class="glass-card">
                <div class="card-title">{comp['short_name']} — Report-Specific Physical vs. Transitional Risks</div>
                <div class="card-copy">
                    Bar categories and weights update dynamically for <strong>{comp['short_name']}</strong> ({comp['disclosure_level']}).
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        categories = [rl["p1"], rl["p2"], rl["p3"], rl["t1"], rl["t2"], rl["t3"]]
        risk_types = ["Physical", "Physical", "Physical", "Transitional", "Transitional", "Transitional"]
        scores = [phys_1, phys_2, phys_3, trans_1, trans_2, trans_3]
        colors = ["#F97316" if rt == "Physical" else "#38BDF8" for rt in risk_types]

        fig_cls = go.Figure(
            data=[
                go.Bar(
                    x=scores,
                    y=categories,
                    orientation="h",
                    marker_color=colors,
                    text=[f"{s:.1f} ({rt})" for s, rt in zip(scores, risk_types)],
                    textposition="outside",
                )
            ]
        )
        fig_cls.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(15,23,42,0.85)",
            font=dict(color="#FFFFFF", size=12),
            xaxis=dict(range=[0, 132], title="Risk Score (0–100)", gridcolor="rgba(148,163,184,0.25)"),
            yaxis=dict(autorange="reversed"),
            margin=dict(l=10, r=20, t=20, b=35),
            height=380,
        )
        st.plotly_chart(fig_cls, use_container_width=True)

    with col_b:
        st.markdown(
            f"""
            <div class="glass-card">
                <div class="card-title">Heat Index (°C) & Heat-Risk Forecast (2026–{2026 + horizon_yrs})</div>
                <div class="card-copy">
                    <strong>Orange line:</strong> Projected Shift Heat Index (°C).<br>
                    <strong>Cyan line:</strong> Compounded Workplace Heat-Risk Score (0–100) at β = {beta_yr:.4f}/yr.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        yrs = list(range(2026, 2026 + max(1, horizon_yrs) + 1))
        hi_line = [round(hi_c + 0.28 * (y - 2026), 2) for y in yrs]
        risk_line = [round(min(100.0, composite_heat_score * ((1.0 + beta_yr) ** (y - 2026))), 1) for y in yrs]

        fig_fc = go.Figure()
        fig_fc.add_trace(
            go.Scatter(
                x=yrs,
                y=hi_line,
                name="Heat Index (°C)",
                mode="lines+markers",
                line=dict(color="#F97316", width=3),
                marker=dict(size=7, color="#F97316"),
                yaxis="y1",
            )
        )
        fig_fc.add_trace(
            go.Scatter(
                x=yrs,
                y=risk_line,
                name="Heat-Risk Score (0–100)",
                mode="lines+markers",
                line=dict(color="#38BDF8", width=3),
                marker=dict(size=7, color="#38BDF8"),
                yaxis="y2",
            )
        )
        fig_fc.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(15,23,42,0.85)",
            font=dict(color="#FFFFFF", size=12),
            xaxis=dict(dtick=1, title="Year", gridcolor="rgba(148,163,184,0.2)"),
            yaxis=dict(title="Heat Index (°C)", range=[min(25, min(hi_line) - 2), max(55, max(hi_line) + 4)], gridcolor="rgba(148,163,184,0.25)"),
            yaxis2=dict(title="Heat-Risk Score (0–100)", range=[0, 105], overlaying="y", side="right", showgrid=False),
            legend=dict(orientation="h", y=1.14, x=0, font=dict(color="#FFFFFF")),
            margin=dict(l=45, r=45, t=40, b=35),
            height=380,
        )
        st.plotly_chart(fig_fc, use_container_width=True)

with t2:
    st.markdown("### 🧮 Core Heat Formulas (Live Substituted Values)")
    st.markdown(
        f"""
        <div class="glass-card">
            <div class="formula-box">
                <strong>Effective Temp:</strong> T_eff = {temp_c}°C + {seg['process_heat_c']}°C (process) + {sh['radiant_c']}°C (shift/radiant) = <strong>{eff_temp_c:.2f}°C</strong><br>
                <strong>OSHA-NIOSH Heat Index:</strong> HI = Rothfusz(T_eff, {rh}%) = <strong>{hi_c:.2f}°C ({hi_f:.1f}°F)</strong> → <strong>{niosh_label}</strong><br>
                <strong>Composite Heat Risk:</strong> 0.58 × {physical_heat_score} (Physical) + 0.42 × {transitional_heat_score} (Transitional) = <strong>{composite_heat_score:.1f} / 100</strong><br>
                <strong>Forecasted Heat Risk:</strong> min(100, {composite_heat_score} × (1 + {beta_yr})^{horizon_yrs}) = <strong>{forecast_heat_score:.1f} / 100</strong><br>
                <strong>Annual Shift Cost:</strong> 8 hrs × {sh['base_loss_rate']} × {loss_mult} × {headcount} workers × {heat_days} days × ₹{wage_inr} = <strong>₹{lost_cost_lakhs:.2f} Lakhs ({lost_hrs_year:,} hrs)</strong>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### 📦 5 Heat Dimensions (Cards & Formulas)")
    dim_cards = [
        ("1. Heat Index Load", d1_heat_load, "min(100, max(0, ((HI_°C - 24) / 28) × 100))", "Ambient + humidity thermal load."),
        ("2. Shift Workload Heat", d2_workload, "min(100, (0.65 × D1 + 35) × (Metabolic / 1.35))", f"Metabolic factor: {sh['metabolic_factor']}x for selected shift."),
        ("3. Cooling & Power Strain", d3_cooling_power, "clamp(Cooling_Vuln×75 + 0.25×D1 + Grid_Add, 5, 100)", "Cooling adequacy & power/grid heat stress."),
        ("4. Workforce Heat Exposure", d4_workforce_heat, "min(100, Unacclimatized_Share×110 + 0.45×D1)", f"Unacclimatized/new shift share: {int(sh['unacclimatized_share']*100)}%."),
        ("5. Productivity & Disclosure Cost", d5_prod_compliance, "min(100, (Lost_Hrs_Worker_Day / 3.0) × 100)", f"Lost time: {lost_hrs_worker_day} hrs/worker-day."),
    ]
    row1 = st.columns(3)
    row2 = st.columns(2)
    grid_slots = [row1[0], row1[1], row1[2], row2[0], row2[1]]

    for slot, (d_title, d_val, d_form, d_desc) in zip(grid_slots, dim_cards):
        with slot:
            st.markdown(
                f"""
                <div class="glass-card">
                    <div class="card-title">{d_title}: <span style="color:#FDBA74;">{d_val} / 100</span></div>
                    <div class="card-copy">{d_desc}</div>
                    <div class="formula-box">{d_form}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

with t3:
    st.markdown("### 🔀 Visual Heat Gatekeeper Flowchart (Physical & Transitional Controls)")
    st.markdown(
        f"""
        <div class="glass-card">
            <div class="card-copy">
                <strong>Current Shift Action:</strong> {work_rest} — <strong>Controls:</strong> {controls}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    hi_branch = "STOP / EXTREME (>115°F)" if hi_f > 115 else ("HIGH (103–115°F)" if hi_f >= 103 else ("MOD (91–102°F)" if hi_f >= 91 else "LOW (<91°F)"))
    cost_branch = "ESCALATE (>₹15L/yr)" if lost_cost_lakhs > 15 else "WITHIN BUDGET (≤₹15L/yr)"

    dot = f"""
    digraph HeatGatekeeper {{
        rankdir=LR;
        bgcolor="transparent";
        node [shape=box, style="rounded,filled", fontname="Inter", fontsize=11, fontcolor="#FFFFFF", color="#38BDF8", fillcolor="#1E293B"];
        edge [color="#CBD5E1", fontcolor="#FFFFFF", fontsize=10];

        A [label="Live Open-Meteo\\n{temp_c}°C, {rh}% RH"];
        B [label="OSHA-NIOSH Heat Index\\n{hi_c}°C ({hi_f}°F)"];
        C [label="Physical Heat Score\\n{physical_heat_score}/100"];
        D [label="Transitional Heat Score\\n{transitional_heat_score}/100"];
        E [label="KRI Check: Heat Band\\n{hi_branch}"];
        F [label="KRI Check: Annual Loss\\n₹{lost_cost_lakhs:.2f}L ({cost_branch})"];
        G [label="Action: {work_rest}\\n{controls}", fillcolor="#7C2D12", color="#FB923C"];

        A -> B -> C;
        B -> D;
        C -> E;
        D -> F;
        E -> G;
        F -> G;
    }}
    """
    st.graphviz_chart(dot, use_container_width=True)

with t4:
    st.markdown("### 📡 Live HTTP API Endpoints & JSON Payloads (Audit Proof)")
    st.markdown(
        f"""
        <div class="glass-card">
            <div class="card-title">1. OpenStreetMap Nominatim & Open-Meteo Forecast API (Live HTTP GET)</div>
            <div class="formula-box">
                <strong>Geocoding GET URL:</strong> {wx['geo_url']}<br>
                <strong>Weather GET URL:</strong> {wx['wx_url']}<br>
                <strong>Response Status:</strong> {wx['status_msg']}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    j_col1, j_col2 = st.columns(2)
    with j_col1:
        st.markdown("**Live Open-Meteo & Geocoding JSON Response**")
        st.json(
            {
                "nominatim_geocode_result": {
                    "display_name": wx["raw_geo_json"].get("display_name", wx["city"]),
                    "lat": wx["lat"],
                    "lon": wx["lon"],
                },
                "open_meteo_current": wx["raw_wx_json"].get("current", {}),
                "open_meteo_daily_tmax": wx["raw_wx_json"].get("daily", {}),
            }
        )
    with j_col2:
        st.markdown("**OSHA-NIOSH Heat Safety Assessment JSON Output**")
        st.json(osha_niosh_payload)

with t5:
    st.markdown(
        f"""
        <div class="glass-card">
            <div class="card-title">📘 Read-Me & Disclosure Honesty Matrix — {comp['short_name']}</div>
            <div class="card-copy">
                <strong>Disclosure Scope:</strong> {comp['disclosure_level']}<br>
                <strong>What Is Real vs. Modeled:</strong> {comp['disclosed_vs_modeled']}<br>
                <strong>Limitations:</strong> Public annual reports and BRSRs do not publish live shop-floor Wet-Bulb Globe Temperature (WBGT) logs or shift-level heat-loss data; therefore, live weather comes from Open-Meteo, risk bands follow NOAA/OSHA-NIOSH standards, and process-heat/cost parameters are explicitly marked model assumptions.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    assump_df = pd.DataFrame(
        [
            {"Data Layer": "Live Outdoor Temp & Humidity", "Source": "Open-Meteo API & OSM Nominatim (2026)", "Status": "Real Live API"},
            {"Data Layer": "Heat Index & Work-Rest Tiers", "Source": "NOAA / OSHA-NIOSH Heat Safety Guidance", "Status": "Standard Formula"},
            {"Data Layer": "Company Segments, Plants & BRSR Scope", "Source": f"{comp['short_name']} Public Filings (FY 2025–26)", "Status": "Disclosed in Filings"},
            {"Data Layer": "Process Heat Adders, Shift Loss Rate & β", "Source": "Team Model Assumptions (SRM 26MM502E, Dec 2026)", "Status": "Explicit Model Assumption"},
        ]
    )
    st.dataframe(assump_df, use_container_width=True, hide_index=True)