import math
import requests
import pandas as pd
import numpy as np
import pydeck as pdk
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="THERMASHIELD | Workplace Heat Risk Engine",
    page_icon="🌡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------------------------------------------------------
# LIGHT ENTERPRISE UI CSS
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

    html, body, .stApp {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        color: #0F172A;
        background-color: #F8FAFC;
    }

    .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 2.5rem !important;
        max-width: 1380px !important;
    }

    header[data-testid="stHeader"],
    div[data-testid="stDecoration"],
    div[data-testid="stToolbar"] {
        background: transparent !important;
        color: #0F172A !important;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF !important;
        border-right: 1px solid #E2E8F0;
    }
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] .stCaption {
        color: #0F172A !important;
    }

    /* General Typography */
    .stMarkdown p, .stMarkdown li, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4 {
        color: #0F172A !important;
    }

    /* Widget Labels */
    label[data-testid="stWidgetLabel"] p {
        color: #334155 !important;
        font-size: 0.83rem !important;
        font-weight: 600 !important;
        margin-bottom: 2px !important;
    }

    /* Selectboxes & Inputs */
    div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 8px !important;
        color: #0F172A !important;
        min-height: 40px !important;
    }
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] div {
        color: #0F172A !important;
        font-size: 0.9rem !important;
    }
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    ul[role="listbox"] {
        background-color: #FFFFFF !important;
        border: 1px solid #CBD5E1 !important;
        box-shadow: 0 4px 12px rgba(15, 23, 42, 0.08) !important;
    }
    ul[role="listbox"] li,
    ul[role="listbox"] li span,
    ul[role="listbox"] li div {
        background-color: #FFFFFF !important;
        color: #0F172A !important;
    }
    ul[role="listbox"] li:hover,
    ul[role="listbox"] li[aria-selected="true"] {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
    }

    div[data-baseweb="input"] > div,
    input[type="text"],
    input[type="number"] {
        background-color: #FFFFFF !important;
        color: #0F172A !important;
        border-color: #CBD5E1 !important;
        border-radius: 8px !important;
        font-size: 0.9rem !important;
    }
    button[data-testid="stNumberInputStepUp"],
    button[data-testid="stNumberInputStepDown"] {
        background-color: #F1F5F9 !important;
        color: #334155 !important;
        border-left: 1px solid #CBD5E1 !important;
    }

    /* Sync Button */
    .stButton > button {
        background-color: #FFFFFF !important;
        color: #0F172A !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        font-size: 0.88rem !important;
        height: 40px !important;
        width: 100% !important;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04) !important;
        transition: all 0.15s ease;
    }
    .stButton > button:hover {
        border-color: #2563EB !important;
        background-color: #F8FAFC !important;
        color: #1D4ED8 !important;
    }
    .stButton > button p, .stButton > button span {
        color: inherit !important;
    }

    /* Slider Styling */
    div[data-testid="stSlider"] [data-baseweb="slider"] div[role="slider"] {
        background-color: #1E3A8A !important;
        border: 2px solid #FFFFFF !important;
    }

    /* Control Panel Card Container */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 12px !important;
        padding: 16px 18px !important;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03) !important;
    }

    /* Telemetry Status Bar */
    .telemetry-bar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 8px;
        background-color: #F1F5F9;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 10px 16px;
        margin: 14px 0 16px 0;
        font-size: 0.84rem;
        color: #475569;
    }
    .telemetry-left {
        font-weight: 500;
        color: #475569;
    }
    .telemetry-right {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.81rem;
        color: #334155;
    }

    /* Enterprise Header Bar */
    .enterprise-header {
        display: flex;
        align-items: center;
        gap: 14px;
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 14px 20px;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
    }
    .brand-icon-box {
        width: 44px;
        height: 44px;
        border-radius: 10px;
        background: linear-gradient(135deg, #1E3A8A 0%, #2563EB 100%);
        color: #FFFFFF;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.35rem;
        flex-shrink: 0;
        box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25);
    }
    .brand-text-wrap {
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    .brand-title-row {
        display: flex;
        align-items: center;
        gap: 10px;
        flex-wrap: wrap;
    }
    .brand-main-name {
        font-size: 1.55rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        color: #0F172A;
        line-height: 1.15;
    }
    .brand-pill {
        font-size: 0.72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        background-color: #EFF6FF;
        color: #1D4ED8;
        border: 1px solid #BFDBFE;
        padding: 2px 8px;
        border-radius: 6px;
    }
    .brand-subtitle {
        font-size: 0.86rem;
        font-weight: 500;
        color: #64748B;
        margin-top: 3px;
        line-height: 1.3;
    }

    /* 4-Column KPI Strip */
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
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 16px 18px;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
    }
    .kpi-label {
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #64748B;
        margin-bottom: 8px;
        font-weight: 700;
    }
    .kpi-value {
        font-size: 1.65rem;
        font-weight: 800;
        color: #0F172A;
        font-variant-numeric: tabular-nums;
        line-height: 1.2;
    }
    .kpi-foot {
        font-size: 0.82rem;
        color: #475569;
        margin-top: 8px;
        line-height: 1.4;
    }

    /* Pastel Risk Badges */
    .badge {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 6px;
        font-size: 0.76rem;
        font-weight: 700;
    }
    .badge-low { background-color: #DCFCE7; color: #15803D; }
    .badge-mod { background-color: #FEF3C7; color: #B45309; }
    .badge-high { background-color: #FFEDD5; color: #C2410C; }
    .badge-crit { background-color: #FEE2E2; color: #B91C1C; }

    /* Clean Bottom-Border Tabs */
    div[data-baseweb="tab-list"] {
        gap: 24px !important;
        background-color: transparent !important;
        border-bottom: 1px solid #E2E8F0 !important;
        padding-bottom: 0px !important;
        margin-bottom: 16px !important;
        flex-wrap: wrap !important;
    }
    div[data-baseweb="tab-highlight"] {
        background-color: #1D4ED8 !important;
        height: 2.5px !important;
    }
    button[data-baseweb="tab"],
    [data-testid="stTab"] button {
        background-color: transparent !important;
        border: none !important;
        border-radius: 0 !important;
        padding: 10px 4px !important;
        opacity: 1 !important;
    }
    button[data-baseweb="tab"] *,
    [data-testid="stTab"] button * {
        color: #64748B !important;
        font-weight: 600 !important;
        font-size: 0.88rem !important;
    }
    button[data-baseweb="tab"]:hover * {
        color: #0F172A !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] *,
    [data-testid="stTab"] button[aria-selected="true"] * {
        color: #1D4ED8 !important;
        font-weight: 700 !important;
    }

    /* Section & Content Cards */
    .glass-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 18px 20px;
        margin-bottom: 14px;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
    }
    .card-title {
        font-size: 1.02rem;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 6px;
    }
    .card-copy {
        font-size: 0.88rem;
        color: #475569;
        line-height: 1.55;
    }
    .formula-box {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.82rem;
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-left: 3px solid #1D4ED8;
        color: #1E293B;
        padding: 10px 14px;
        border-radius: 8px;
        margin-top: 10px;
        line-height: 1.6;
        overflow-x: auto;
    }

    /* Sidebar Report Links */
    .report-link {
        display: block;
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 10px 12px;
        margin-bottom: 8px;
        text-decoration: none !important;
        color: #0F172A !important;
        font-size: 0.84rem;
        line-height: 1.4;
    }
    .report-link:hover {
        border-color: #1D4ED8;
        background-color: #EFF6FF;
    }
    .page-pill {
        display: inline-block;
        background-color: #DBEAFE;
        color: #1D4ED8;
        padding: 2px 8px;
        border-radius: 5px;
        font-size: 0.74rem;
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
        "status_msg": f"Offline Fallback · {city_name} (18.52°N, 73.86°E)",
    }
    try:
        geo_params = {"q": f"{city_name}, India", "format": "json", "limit": 1}
        geo_resp = requests.get(
            geo_endpoint,
            params=geo_params,
            headers={"User-Agent": "THERMASHIELD/2.3"},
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
            "status_msg": f"Live Open-Meteo OK (HTTP {wx_resp.status_code}) · {place} ({lat:.2f}°N, {lon:.2f}°E)",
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
# DYNAMIC COMPANY SELECTION & ENTERPRISE TOP BAR
# -----------------------------------------------------------------------------
top_col1, top_col2 = st.columns([2.4, 1.2], vertical_alignment="center")
with top_col1:
    st.markdown(
        """
        <div class="enterprise-header">
            <div class="brand-icon-box">🌡️</div>
            <div class="brand-text-wrap">
                <div class="brand-title-row">
                    <span class="brand-main-name">THERMASHIELD</span>
                    <span class="brand-pill">BRSR &amp; OHS Telemetry</span>
                </div>
                <div class="brand-subtitle">
                    Workplace Heat &amp; Shift Continuity Engine
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with top_col2:
    company_key = st.selectbox(
        "Active Corporate Entity",
        list(COMPANIES.keys()),
    )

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
# SIDEBAR (Direct Filings & Reference Links)
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        f"""
        <div style="padding:12px 14px;background:#EFF6FF;border:1px solid #BFDBFE;border-radius:10px;margin-bottom:14px;">
            <div style="font-size:0.74rem;font-weight:700;color:#1D4ED8;text-transform:uppercase;">Active Corporate Entity</div>
            <div style="font-size:1.15rem;font-weight:700;color:#0F172A;margin-top:2px;">{comp['short_name']}</div>
            <div style="font-size:0.8rem;color:#475569;margin-top:3px;">{comp['tier_badge']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(f"### 📄 {comp['short_name']} Direct Filings")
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

# -----------------------------------------------------------------------------
# UNIFIED 3-ROW x 4-COLUMN INPUT PANEL
# -----------------------------------------------------------------------------
with st.container(border=True):
    r1_c1, r1_c2, r1_c3 = st.columns(3)
    with r1_c1:
        segment = st.selectbox("Operating Segment / Plant Unit", seg_names, key="active_segment")
        seg = comp_segments[segment]
        if st.session_state.get("last_segment") != segment:
            st.session_state["last_segment"] = segment
            st.session_state["city_val"] = seg["default_city"]
    with r1_c2:
        shift_name = st.selectbox("Shift & Exertion Profile", list(SHIFT_PROFILES.keys()))
        sh = SHIFT_PROFILES[shift_name]
    with r1_c3:
        scenario = st.selectbox(
            "Stress Scenario",
            [
                "Current Baseline",
                "2026 Peak Heatwave (+4.5°C)",
                "Grid Power-Cut + Cooling Strain (+6.0°C)",
                "Cooling & Shift Controls Applied (-3.5°C)",
            ],
        )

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

    r2_c1, r2_c2, r2_c3, r2_c4 = st.columns(4)
    with r2_c1:
        city = st.text_input("Facility Location (India)", key="city_val")
    wx = get_live_weather(city)

    with r2_c2:
        temp_c = st.number_input(
            "Ambient Temperature (°C)",
            min_value=10.0,
            max_value=52.0,
            value=round(min(52.0, max(10.0, wx["temp_c"] + scen_delta_c)), 1),
            step=0.1,
        )
    with r2_c3:
        rh = st.number_input(
            "Relative Humidity (%)",
            min_value=5.0,
            max_value=100.0,
            value=round(wx["humidity"], 0),
            step=1.0,
        )
    with r2_c4:
        st.markdown("<div style='height: 22px;'></div>", unsafe_allow_html=True)
        if st.button("↻ Sync Live Open-Meteo"):
            get_live_weather.clear()
            wx = get_live_weather(city)

    r3_c1, r3_c2, r3_c3, r3_c4 = st.columns(4)
    with r3_c1:
        headcount = st.number_input("Shift Workers (Headcount)", min_value=10, max_value=5000, step=10, key="headcount_val")
    with r3_c2:
        wage_inr = st.number_input("Loaded Cost / Worker-Hr (₹)", min_value=50, max_value=2000, step=10, key="wage_val")
    with r3_c3:
        heat_days = st.number_input("High-Heat Days / Year", min_value=5, max_value=240, value=75, step=5)
    with r3_c4:
        horizon_yrs = st.slider(
            f"Forecast Horizon: {st.session_state.get('horizon_slider', 5)} yrs (to {2026 + st.session_state.get('horizon_slider', 5)})",
            min_value=0,
            max_value=10,
            value=5,
            key="horizon_slider",
        )

# -----------------------------------------------------------------------------
# LIVE TELEMETRY STRIP
# -----------------------------------------------------------------------------
st.markdown(
    f"""
    <div class="telemetry-bar">
        <div class="telemetry-left">{wx['status_msg']}</div>
        <div class="telemetry-right">Open-Meteo: {wx['temp_c']:.1f}°C &nbsp;|&nbsp; {wx['humidity']:.0f}% RH &nbsp;|&nbsp; 7d Max {wx['tmax_7d']:.1f}°C</div>
    </div>
    """,
    unsafe_allow_html=True,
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
    "engine": "THERMASHIELD",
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
            <div class="kpi-label">EFFECTIVE SHIFT HEAT INDEX</div>
            <div class="kpi-value">{hi_c:.1f} °C ({hi_f:.1f}°F)</div>
            <div class="kpi-foot"><span class="badge {badge_cls}">{niosh_label}</span></div>
        </div>
        <div class="kpi-card">
            <div class="kpi-label">COMPOSITE HEAT RISK</div>
            <div class="kpi-value">{composite_heat_score:.1f} / 100</div>
            <div class="kpi-foot">Physical: <strong>{physical_heat_score}</strong> · Transitional: <strong>{transitional_heat_score}</strong></div>
        </div>
        <div class="kpi-card">
            <div class="kpi-label">FORECAST HEAT RISK ({2026 + horizon_yrs})</div>
            <div class="kpi-value">{forecast_heat_score:.1f} / 100</div>
            <div class="kpi-foot">Est. Heat Index: <strong>{forecast_hi_c:.1f} °C</strong> (β = {beta_yr:.4f})</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-label">ANNUAL SHIFT HEAT COST</div>
            <div class="kpi-value">₹ {lost_cost_lakhs:.2f} L</div>
            <div class="kpi-foot">{lost_hrs_year:,} hrs/yr ({lost_hrs_worker_day} hrs/worker/day)</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# TABS
# -----------------------------------------------------------------------------
t1, t2, t3, t4, t5 = st.tabs(
    [
        "1. Risk Breakdown & Forecast",
        "2. Formulas & 5 Dimensions",
        "3. Gatekeeper & Filings",
        "4. Live HTTP & JSON Audit",
        "5. Disclosure & Assumptions",
    ]
)

with t1:
    col_a, col_b = st.columns(2)
    rl = comp["risk_labels"]

    with col_a:
        st.markdown(
            f"""
            <div class="glass-card">
                <div class="card-title">{comp['short_name']} — Physical vs. Transitional Heat Risks</div>
                <div class="card-copy">
                    Category scores and weights dynamically reflect <strong>{comp['short_name']}</strong> ({comp['tier_badge']}).
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        categories = [rl["p1"], rl["p2"], rl["p3"], rl["t1"], rl["t2"], rl["t3"]]
        risk_types = ["Physical", "Physical", "Physical", "Transitional", "Transitional", "Transitional"]
        scores = [phys_1, phys_2, phys_3, trans_1, trans_2, trans_3]
        colors = ["#EA580C" if rt == "Physical" else "#1D4ED8" for rt in risk_types]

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
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#F8FAFC",
            font=dict(color="#0F172A", size=12),
            xaxis=dict(range=[0, 132], title="Risk Score (0–100)", gridcolor="#E2E8F0"),
            yaxis=dict(autorange="reversed"),
            margin=dict(l=10, r=20, t=20, b=35),
            height=380,
        )
        st.plotly_chart(fig_cls, use_container_width=True)

    with col_b:
        st.markdown(
            f"""
            <div class="glass-card">
                <div class="card-title">Heat Index (°C) & Heat-Risk Trajectory (2026–{2026 + horizon_yrs})</div>
                <div class="card-copy">
                    <strong>Orange line:</strong> Projected Shift Heat Index (°C). &nbsp;|&nbsp;
                    <strong>Blue line:</strong> Compounded Workplace Heat-Risk Score (0–100) at β = {beta_yr:.4f}/yr.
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
                line=dict(color="#EA580C", width=3),
                marker=dict(size=7, color="#EA580C"),
                yaxis="y1",
            )
        )
        fig_fc.add_trace(
            go.Scatter(
                x=yrs,
                y=risk_line,
                name="Heat-Risk Score (0–100)",
                mode="lines+markers",
                line=dict(color="#1D4ED8", width=3),
                marker=dict(size=7, color="#1D4ED8"),
                yaxis="y2",
            )
        )
        fig_fc.update_layout(
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#F8FAFC",
            font=dict(color="#0F172A", size=12),
            xaxis=dict(dtick=1, title="Year", gridcolor="#E2E8F0"),
            yaxis=dict(
                title="Heat Index (°C)",
                range=[min(15, min(hi_line) - 2), max(55, max(hi_line) + 4)],
                gridcolor="#E2E8F0",
            ),
            yaxis2=dict(title="Heat-Risk Score (0–100)", range=[0, 105], overlaying="y", side="right", showgrid=False),
            legend=dict(orientation="h", y=1.14, x=0, font=dict(color="#0F172A")),
            margin=dict(l=45, r=45, t=40, b=35),
            height=380,
        )
        st.plotly_chart(fig_fc, use_container_width=True)

    st.markdown(f"#### Spatial Facility Heat-Stress Footprint ({wx['city']})")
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
        get_fill_color="[234, 88, 12, 110]",
        get_line_color="[29, 78, 216, 220]",
        line_width_min_pixels=2,
        pickable=True,
    )
    view_state = pdk.ViewState(latitude=wx["lat"], longitude=wx["lon"], zoom=9, pitch=20)
    st.pydeck_chart(
        pdk.Deck(
            map_style="https://basemaps.cartocdn.com/gl/positron-gl-style/style.json",
            initial_view_state=view_state,
            layers=[layer_circle],
            tooltip={"text": "{city}\nHeat Index: {heat_index_c}°C\nHeat Risk: {risk_score}/100"},
        )
    )

with t2:
    st.markdown("#### Core Heat Formulas (Live Substituted Values)")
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

    st.markdown("#### 5 Heat Dimensions (Cards & Formulas)")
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
                    <div class="card-title">{d_title}: <span style="color:#1D4ED8;">{d_val} / 100</span></div>
                    <div class="card-copy">{d_desc}</div>
                    <div class="formula-box">{d_form}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

with t3:
    st.markdown("#### Visual Heat Gatekeeper Flowchart & Corporate Filings")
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
        node [shape=box, style="rounded,filled", fontname="Inter", fontsize=11, fontcolor="#0F172A", color="#1D4ED8", fillcolor="#FFFFFF"];
        edge [color="#64748B", fontcolor="#0F172A", fontsize=10];

        A [label="Live Open-Meteo\\n{temp_c}°C, {rh}% RH"];
        B [label="OSHA-NIOSH Heat Index\\n{hi_c}°C ({hi_f}°F)"];
        C [label="Physical Heat Score\\n{physical_heat_score}/100"];
        D [label="Transitional Heat Score\\n{transitional_heat_score}/100"];
        E [label="KRI Check: Heat Band\\n{hi_branch}"];
        F [label="KRI Check: Annual Loss\\n₹{lost_cost_lakhs:.2f}L ({cost_branch})"];
        G [label="Action: {work_rest}\\n{controls}", fillcolor="#EFF6FF", color="#1D4ED8"];

        A -> B -> C;
        B -> D;
        C -> E;
        D -> F;
        E -> G;
        F -> G;
    }}
    """
    st.graphviz_chart(dot, use_container_width=True)

    st.markdown(f"#### {comp['short_name']} Reference Filings (FY 2025–26)")
    f_cols = st.columns(len(comp["reports"]))
    for col, r in zip(f_cols, comp["reports"]):
        with col:
            st.markdown(
                f"""
                <a class="report-link" href="{r['url']}" target="_blank">
                    <div><strong>{r['title']}</strong></div>
                    <span class="page-pill">{r['page']}</span>
                </a>
                """,
                unsafe_allow_html=True,
            )

with t4:
    st.markdown("#### Live HTTP API Endpoints & JSON Payloads (Audit Proof)")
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
            <div class="card-title">Disclosure & Assumptions Matrix — {comp['short_name']}</div>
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