"""
SACHA Field · Drilling Performance Dashboard
SLB · Bloque Coca-Payamino · Sinopec
Desarrollado por: Napoleon Toscano Freire · WCD
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import io
import json
from datetime import datetime

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="SACHA · Drilling Performance · SLB",
    page_icon="🛢",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  MASTER DATA
# ─────────────────────────────────────────────
WELLS_RAW = [
    {"name": "SACHA-500 TIPO S",
     "s26": (29.56, 24.55, 405,  0.45, None, None),
     "s16": (154.58,91.05, 4962, 0.45, None, None),
     "s16i":(None,  None,  None, None, None, None),
     "s12": (75.30, 58.72, 3993, 0.32, None, None),
     "s85": (56.16, 40.00, 820,  0.29, None, None)},
    {"name": "SACHA-508 TIPO J",
     "s26": (32.50, 28.70, 445,  9.31, None, None),
     "s16": (445.00,85.71, 5271, 9.31, None, None),
     "s16i":(None,  None,  None, None, None, None),
     "s12": (66.22, 52.54, 3993, 0.11, None, None),
     "s85": (61.38, 48.36, 798,  0.04, None, None)},
    {"name": "SACHA-501 TIPO S",
     "s26": (34.35, 27.27, 450,  18.87,None, None),
     "s16": (188.00,102.50,5998, 18.87,None, None),
     "s16i":(None,  None,  None, None, None, None),
     "s12": (46.81, 38.99, 3314, 15.11,None, None),
     "s85": (56.83, 46.47, 790,  9.45, None, None)},
    {"name": "SACHA-504 TIPO S",
     "s26": (21.92, 18.79, 263,  None, None, None),
     "s16": (193.80,102.70,6571, None, None, None),
     "s16i":(None,  None,  None, None, None, None),
     "s12": (47.00, 38.10, 3182, 0.17, None, None),
     "s85": (59.10, 42.50, 680,  0.34, None, None)},
    {"name": "SACHA-505 TIPO S",
     "s26": (31.24, 29.82, 328,  3.10, None, None),
     "s16": (224.30,112.60,6079, 3.10, None, None),
     "s16i":(None,  None,  None, None, None, None),
     "s12": (58.80, 48.40, 3192, 0.09, None, None),
     "s85": (66.00, 51.00, 758,  0.04, None, None)},
    {"name": "SACHA-506 TIPO J",
     "s26": (27.07, 23.79, 333,  None, None, None),
     "s16": (235.18,112.38,6350, None, None, None),
     "s16i":(None,  None,  None, None, None, None),
     "s12": (49.79, 41.05, 3510, None, None, None),
     "s85": (53.53, 39.56, 712,  7.52, None, None)},
    {"name": "SACHA-507 TIPO J",
     "s26": (25.86, 23.64, 331,  20.42,None, None),
     "s16": (210.32,116.20,5868, 20.42,None, None),
     "s16i":(None,  None,  None, None, None, None),
     "s12": (53.10, 43.63, 3643, 14.21,None, None),
     "s85": (50.07, 36.33, 781,  7.68, None, None)},
    {"name": "SACHA-503 TIPO S",
     "s26": (27.25, 25.15, 327,  0.10, None, None),
     "s16": (235.30,114.50,6071, 0.10, None, None),
     "s16i":(None,  None,  None, None, None, None),
     "s12": (54.80, 45.00, 3196, 0.07, None, None),
     "s85": (63.10, 50.90, 738,  0.04, None, None)},
    {"name": "SACHA-502 TIPO J",
     "s26": (20.19, 18.17, 327,  12.60,None, None),
     "s16": (247.33,116.39,5936, 12.60,None, None),
     "s16i":(None,  None,  None, None, None, None),
     "s12": (40.10, 31.10, 4264, 69.33,None, None),
     "s85": (42.90, 34.40, 1429, 70.65,None, None)},
    {"name": "SACHA-623 TIPO S",
     "s26": (27.19, 19.24, 404,  6.45, None, None),
     "s16": (203.21,100.92,6005, 6.45, None, None),
     "s16i":(None,  None,  None, None, None, None),
     "s12": (42.83, 35.29, 3123, 6.00, None, None),
     "s85": (41.44, 32.17, 772,  0.73, None, None)},
    {"name": "SACHA-620 TIPO S",
     "s26": (25.42, 20.47, 389,  0.45, None, None),
     "s16": (125.94,90.76, 5835, 0.45, None, None),
     "s16i":(None,  None,  None, None, None, None),
     "s12": (63.41, 45.96, 3140, 0.68, None, None),
     "s85": (44.48, 33.29, 749,  0.58, None, None)},
    {"name": "SACHA-624 TIPO J",
     "s26": (24.92, 18.33, 385,  48.10,None, None),
     "s16": (200.25,108.70,7283, 48.10,None, None),
     "s16i":(None,  None,  None, None, None, None),
     "s12": (41.03, 31.94, 4616, 42.21,None, None),
     "s85": (43.25, 32.16, 1029, 39.80,None, None)},
    {"name": "SACHA-621 TIPO J",
     "s26": (23.70, 21.00, 388,  42.00,None, None),
     "s16": (134.00,78.00, 6956, 42.00,None, None),
     "s16i":(None,  None,  None, None, None, None),
     "s12": (47.45, 34.39, 4367, 35.10,None, None),
     "s85": (43.67, 32.10, 931,  30.56,None, None)},
]

SECTIONS = {
    "s26":  '26" Conductor',
    "s16":  '16" Surface',
    "s16i": '16" Intermediate',
    "s12":  '12¼" Intermediate',
    "s85":  '8½" Production',
}
SECTION_KEYS = list(SECTIONS.keys())
SECTION_COLORS = {
    "s26":  "#1F3864",
    "s16":  "#2B58A1",
    "s16i": "#1a4a7a",
    "s12":  "#0D47A1",
    "s85":  "#0288D1",
}

# ─────────────────────────────────────────────
#  HELPERS — build DataFrame
# ─────────────────────────────────────────────
@st.cache_data
def build_df(wells_raw):
    rows = []
    for w in wells_raw:
        for sk, slbl in SECTIONS.items():
            vals = w[sk]
            net, avg, ft, incl_in, incl_max, incl_out = vals
            rows.append({
                "well":     w["name"],
                "section":  slbl,
                "sec_key":  sk,
                "net_rop":  net,
                "avg_rop":  avg,
                "footage":  ft,
                "incl_in":  incl_in,
                "incl_max": incl_max,
                "incl_out": incl_out,
            })
    return pd.DataFrame(rows)

def well_totals(df_well):
    secs = df_well.dropna(subset=["net_rop"])
    if secs.empty:
        return None
    total_ft = secs["footage"].fillna(0).sum()
    ft_net = secs.dropna(subset=["net_rop","footage"])
    net_w = (ft_net["net_rop"]*ft_net["footage"]).sum() / ft_net["footage"].sum() if not ft_net.empty else None
    ft_avg = secs.dropna(subset=["avg_rop","footage"])
    avg_w = (ft_avg["avg_rop"]*ft_avg["footage"]).sum() / ft_avg["footage"].sum() if not ft_avg.empty else None
    incl_vals = pd.concat([secs["incl_in"], secs["incl_max"], secs["incl_out"]]).dropna()
    max_incl = incl_vals.max() if not incl_vals.empty else None
    return {"net_rop": net_w, "avg_rop": avg_w, "footage": total_ft, "incl_max": max_incl}

# ─────────────────────────────────────────────
#  SESSION STATE
# ─────────────────────────────────────────────
if "df" not in st.session_state:
    st.session_state.df = build_df(WELLS_RAW)
if "field_name" not in st.session_state:
    st.session_state.field_name = "SACHA"

df = st.session_state.df

# ─────────────────────────────────────────────
#  CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@400;600;700;800&family=Barlow:wght@300;400;500;600&display=swap');

html, body, [class*="css"] { font-family: 'Barlow', sans-serif; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0D1B2E 0%, #1F3864 100%);
    border-right: 2px solid #0000FF;
}
[data-testid="stSidebar"] * { color: #e8edf5 !important; }
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stMultiSelect label,
[data-testid="stSidebar"] .stCheckbox label { 
    font-family: 'Barlow Condensed', sans-serif !important;
    font-weight: 700 !important;
    font-size: 13px !important;
    letter-spacing: 0.5px;
    color: #00CCFF !important;
}
[data-testid="stSidebar"] .stSelectbox > div > div,
[data-testid="stSidebar"] .stMultiSelect > div > div {
    background: rgba(255,255,255,0.07) !important;
    border: 1px solid rgba(0,204,255,0.3) !important;
    border-radius: 4px !important;
}

/* Main header */
.dash-header {
    background: linear-gradient(135deg, #0D1B2E 0%, #1F3864 60%, #0000FF 100%);
    padding: 18px 24px;
    border-radius: 8px;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 3px solid #0000FF;
}
.slb-badge {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 28px; font-weight: 900; letter-spacing: 3px;
    background: #0000FF; color: white;
    padding: 4px 14px; border-radius: 3px;
}
.dash-title {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 26px; font-weight: 800; color: white;
    letter-spacing: 1px; margin-left: 14px;
}
.dash-sub {
    font-size: 12px; color: rgba(255,255,255,0.55);
    font-family: 'Barlow Condensed', sans-serif;
    letter-spacing: 0.5px;
}
.dash-meta { text-align: right; }
.dash-meta .field-lbl {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 22px; font-weight: 800; color: #00CCFF;
}

/* KPI cards */
.kpi-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 12px; margin-bottom: 20px; }
.kpi-card {
    background: white; border-radius: 8px;
    padding: 14px 16px; border-left: 4px solid;
    box-shadow: 0 2px 12px rgba(0,0,0,0.08);
    transition: transform 0.15s;
}
.kpi-card:hover { transform: translateY(-2px); }
.kpi-val { font-family: 'Barlow Condensed', sans-serif; font-size: 28px; font-weight: 800; }
.kpi-lbl { font-size: 11px; color: #6B7A99; text-transform: uppercase; letter-spacing: 0.5px; margin-top: 2px; }
.kpi-delta { font-size: 11px; font-weight: 600; margin-top: 4px; }
.kpi-delta.up { color: #22aa55; }
.kpi-delta.dn { color: #cc3333; }

/* Section tabs */
.sec-tab-active {
    background: #0000FF !important; color: white !important;
    border-radius: 4px; font-weight: 700;
}

/* Analysis box */
.analysis-box {
    background: linear-gradient(135deg, #f0f4ff, #e8f0fe);
    border: 1px solid #c3d3fa; border-radius: 8px;
    padding: 16px 20px; margin-top: 8px;
}
.analysis-title {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 16px; font-weight: 800; color: #1F3864; margin-bottom: 8px;
}
.analysis-item { font-size: 13px; color: #2a3a5a; margin-bottom: 4px; }

/* Metric row */
.metric-row {
    display: flex; gap: 10px; flex-wrap: wrap; margin: 10px 0;
}
.metric-pill {
    background: white; border: 1px solid #dde4f0;
    border-radius: 20px; padding: 4px 14px;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 13px; font-weight: 700; color: #1F3864;
}

/* Plotly chart containers */
.chart-container {
    background: white; border-radius: 8px;
    box-shadow: 0 2px 16px rgba(0,0,0,0.07);
    padding: 4px; margin-bottom: 16px;
}

/* Table styling */
.stDataFrame { border-radius: 8px; overflow: hidden; }

/* Buttons */
.stButton > button {
    font-family: 'Barlow Condensed', sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: 0.5px;
    border-radius: 4px !important;
    transition: all 0.15s !important;
}
.stButton > button:hover { transform: translateY(-1px); }

/* Divider */
.section-divider {
    height: 2px;
    background: linear-gradient(90deg, #0000FF, transparent);
    margin: 16px 0; border-radius: 2px;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  SIDEBAR — Controls
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 12px 0 8px'>
      <div style='font-family:Barlow Condensed,sans-serif; font-size:22px; font-weight:900;
                  letter-spacing:3px; background:#0000FF; color:white; 
                  padding:4px 18px; border-radius:3px; display:inline-block'>SLB</div>
      <div style='font-size:11px; color:rgba(255,255,255,0.4); margin-top:6px; 
                  font-family:Barlow Condensed,sans-serif; letter-spacing:1px'>
        DRILLING PERFORMANCE
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    # Field name
    field_name = st.text_input("📍 Campo", value=st.session_state.field_name).upper()
    st.session_state.field_name = field_name

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    # Well filter
    all_wells = sorted(df["well"].unique().tolist())
    selected_wells = st.multiselect(
        "🛢 Pozos en gráficas",
        options=all_wells,
        default=all_wells,
        help="Selecciona los pozos a incluir en todas las gráficas"
    )
    if not selected_wells:
        selected_wells = all_wells

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    # Section view
    section_view = st.selectbox(
        "📐 Sección a analizar",
        options=list(SECTIONS.values()) + ["🛢 Pozo Completo"],
        index=0
    )

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    # Inclination mode
    incl_mode = st.selectbox(
        "📐 Modo de inclinación",
        options=["Incl. In", "Incl. Máx", "Incl. Out"],
        index=0
    )
    incl_col = {"Incl. In": "incl_in", "Incl. Máx": "incl_max", "Incl. Out": "incl_out"}[incl_mode]
    incl_color = {"Incl. In": "#00CCFF", "Incl. Máx": "#FF6666", "Incl. Out": "#44FF88"}[incl_mode]

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    # Series toggles
    st.markdown('<div style="font-family:Barlow Condensed,sans-serif;font-size:13px;font-weight:700;color:#00CCFF;letter-spacing:1px">SERIES VISIBLES</div>', unsafe_allow_html=True)
    col1s, col2s = st.columns(2)
    with col1s:
        show_net   = st.checkbox("Net ROP",  value=True)
        show_incl  = st.checkbox("Incl.",    value=True)
    with col2s:
        show_avg   = st.checkbox("Avg ROP",  value=True)
        show_ftg   = st.checkbox("Footage",  value=True)

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    # Well type filter
    well_types = st.multiselect(
        "🔩 Tipo de pozo",
        options=["TIPO S", "TIPO J"],
        default=["TIPO S", "TIPO J"]
    )

    # Apply well type filter
    selected_wells = [w for w in selected_wells if any(t in w for t in well_types)]
    if not selected_wells:
        selected_wells = [w for w in all_wells if any(t in w for t in well_types)]

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div style='font-size:10px;color:rgba(255,255,255,0.3);text-align:center;
                font-family:Barlow Condensed,sans-serif;padding:8px 0'>
        WCD · v10.0 · {datetime.now().strftime('%d %b %Y')}
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  FILTERED DATA
# ─────────────────────────────────────────────
df_filt = df[df["well"].isin(selected_wells)].copy()

# ─────────────────────────────────────────────
#  HEADER
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="dash-header">
  <div style="display:flex;align-items:center">
    <div class="slb-badge">SLB</div>
    <div style="margin-left:16px">
      <div class="dash-title">{field_name} · DRILLING PERFORMANCE DASHBOARD</div>
      <div class="dash-sub">Bloque Coca-Payamino · Sinopec · Rig SNP-127 · WCD</div>
    </div>
  </div>
  <div class="dash-meta">
    <div class="field-lbl">{field_name}</div>
    <div style="font-size:11px;color:rgba(255,255,255,0.45);font-family:Barlow Condensed,sans-serif">
      {len(selected_wells)} pozos activos · {datetime.now().strftime('%d %b %Y %H:%M')}
    </div>
    <div style="font-size:10px;color:rgba(255,255,255,0.3);font-family:Barlow Condensed,sans-serif;margin-top:2px">
      {section_view} · {incl_mode}
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  GLOBAL KPIs
# ─────────────────────────────────────────────
def compute_kpis(df_f):
    all_secs = df_f.dropna(subset=["net_rop"])
    total_ft = df_f["footage"].sum()
    best_net = df_f["net_rop"].max()
    best_well_net = df_f.loc[df_f["net_rop"].idxmax(), "well"] if not df_f["net_rop"].isna().all() else "—"
    avg_net_global = df_f["net_rop"].mean()
    avg_avg_global = df_f["avg_rop"].mean()
    eff = (avg_net_global / avg_avg_global * 100) if avg_avg_global else 0
    tipo_s = df_f[df_f["well"].str.contains("TIPO S")]["net_rop"].mean()
    tipo_j = df_f[df_f["well"].str.contains("TIPO J")]["net_rop"].mean()
    return {
        "total_ft": total_ft,
        "best_net": best_net,
        "best_well": best_well_net,
        "avg_net": avg_net_global,
        "avg_avg": avg_avg_global,
        "eff": eff,
        "tipo_s": tipo_s,
        "tipo_j": tipo_j,
    }

kpis = compute_kpis(df_filt)

k1, k2, k3, k4, k5 = st.columns(5)
with k1:
    st.metric("📏 Footage Total", f"{kpis['total_ft']:,.0f} ft", help="Suma de todos los footage")
with k2:
    st.metric("🚀 Mejor Net ROP", f"{kpis['best_net']:.1f} ft/h" if kpis['best_net'] else "—",
              help=f"Pozo: {kpis['best_well']}")
with k3:
    st.metric("⚡ Net ROP Prom.", f"{kpis['avg_net']:.1f} ft/h" if not np.isnan(kpis['avg_net']) else "—")
with k4:
    st.metric("📊 Eficiencia", f"{kpis['eff']:.1f}%", help="Net ROP / Avg ROP × 100")
with k5:
    delta_sj = kpis['tipo_s'] - kpis['tipo_j'] if not (np.isnan(kpis['tipo_s']) or np.isnan(kpis['tipo_j'])) else 0
    st.metric("🔩 Tipo S vs J", f"Δ {abs(delta_sj):.1f} ft/h",
              delta=f"S {'>' if delta_sj>0 else '<'} J")

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  MAIN TABS
# ─────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Gráficas por Sección",
    "🛢 Pozo Completo",
    "📈 Comparativa & Análisis",
    "📋 Tabla de Datos",
    "📤 Exportar"
])

# ════════════════════════════════════════════
# TAB 1 — SECTION CHARTS
# ════════════════════════════════════════════
with tab1:
    # Determine which sections to show
    if section_view == "🛢 Pozo Completo":
        sec_keys_to_show = SECTION_KEYS
    else:
        sec_keys_to_show = [k for k, v in SECTIONS.items() if v == section_view]

    for sk in sec_keys_to_show:
        slbl = SECTIONS[sk]
        df_sec = df_filt[df_filt["sec_key"] == sk].copy()
        df_sec = df_sec.dropna(how="all", subset=["net_rop","avg_rop","footage"])
        if df_sec.empty:
            st.info(f"Sin datos para {slbl}")
            continue

        wells_lbl = [w.replace(" TIPO ", "\nTIPO ") for w in df_sec["well"]]

        fig = make_subplots(specs=[[{"secondary_y": True}]])

        # Net ROP bars
        if show_net:
            fig.add_trace(go.Bar(
                name="Net ROP (ft/h)", x=wells_lbl, y=df_sec["net_rop"],
                marker_color="#0000FF", marker_line_width=0,
                text=[f"{v:.1f}" if pd.notna(v) else "" for v in df_sec["net_rop"]],
                textposition="outside", textfont=dict(size=16, family="Barlow Condensed", color="#0000AA", weight="bold"),
                offsetgroup=1,
            ), secondary_y=False)

        # Avg ROP bars
        if show_avg:
            fig.add_trace(go.Bar(
                name="Avg ROP (ft/h)", x=wells_lbl, y=df_sec["avg_rop"],
                marker_color="#A6A6A6", marker_line_width=0,
                text=[f"{v:.1f}" if pd.notna(v) else "" for v in df_sec["avg_rop"]],
                textposition="outside", textfont=dict(size=14, family="Barlow Condensed", color="#555", weight="bold"),
                offsetgroup=2,
            ), secondary_y=False)

        # Inclination line
        if show_incl:
            incl_vals = df_sec[incl_col]
            fig.add_trace(go.Scatter(
                name=incl_mode, x=wells_lbl, y=incl_vals,
                mode="lines+markers+text",
                line=dict(color=incl_color, width=3),
                marker=dict(size=12, color=incl_color, line=dict(color="white", width=2)),
                text=[f"{v:.1f}°" if pd.notna(v) else "" for v in incl_vals],
                textposition="top center",
                textfont=dict(size=14, family="Barlow Condensed", color=incl_color, weight="bold"),
                connectgaps=True,
            ), secondary_y=True)

        # Footage line
        if show_ftg:
            fig.add_trace(go.Scatter(
                name="Footage (ft)", x=wells_lbl, y=df_sec["footage"],
                mode="lines+markers+text",
                line=dict(color="#ED7D31", width=3, dash="dot"),
                marker=dict(size=10, symbol="square", color="#ED7D31", line=dict(color="white", width=2)),
                text=[f"{v/1000:.1f}k" if pd.notna(v) else "" for v in df_sec["footage"]],
                textposition="bottom center",
                textfont=dict(size=13, family="Barlow Condensed", color="#C06020", weight="bold"),
                connectgaps=True,
                yaxis="y3",
            ), secondary_y=False)

        n_wells = len(df_sec)
        bar_w = max(0.15, min(0.35, 0.6 / max(n_wells, 1)))

        fig.update_layout(
            title=dict(
                text=f"<b>{slbl}</b>  ·  ROP Performance",
                font=dict(family="Barlow Condensed", size=22, color="#0D1B2E"),
                x=0, xanchor="left",
            ),
            plot_bgcolor="white",
            paper_bgcolor="white",
            height=520,
            barmode="group",
            bargap=0.25,
            bargroupgap=0.05,
            margin=dict(l=70, r=80, t=70, b=120),
            legend=dict(
                orientation="h", y=-0.22, x=0.5, xanchor="center",
                font=dict(family="Barlow Condensed", size=15, color="#1F3864"),
                bgcolor="rgba(240,244,255,0.9)",
                bordercolor="#C8D5F0", borderwidth=1,
            ),
            font=dict(family="Barlow Condensed"),
        )
        fig.update_xaxes(
            tickfont=dict(family="Barlow Condensed", size=15, color="#181818"),
            tickangle=-35,
            gridcolor="rgba(0,0,0,0.04)",
            linecolor="#dde4f0",
        )
        fig.update_yaxes(
            title_text="ROP (ft/h)",
            title_font=dict(family="Barlow Condensed", size=18, color="#0000AA", weight="bold"),
            tickfont=dict(family="Barlow Condensed", size=15, color="#0000AA"),
            gridcolor="rgba(0,0,0,0.05)",
            secondary_y=False,
            rangemode="tozero",
        )
        fig.update_yaxes(
            title_text=f"{incl_mode} (°)",
            title_font=dict(family="Barlow Condensed", size=18, color=incl_color, weight="bold"),
            tickfont=dict(family="Barlow Condensed", size=15, color=incl_color),
            ticksuffix="°",
            secondary_y=True,
            rangemode="tozero",
            showgrid=False,
        )
        # Add footage axis annotation
        if show_ftg:
            fig.add_annotation(
                x=1.06, y=0.5, xref="paper", yref="paper",
                text="Footage (ft) →", textangle=-90,
                font=dict(family="Barlow Condensed", size=16, color="#C06020", weight="bold"),
                showarrow=False,
            )

        st.plotly_chart(fig, use_container_width=True)

        # Quick stats below chart
        with st.expander(f"📊 Estadísticas rápidas — {slbl}", expanded=False):
            c1, c2, c3, c4 = st.columns(4)
            net_vals = df_sec["net_rop"].dropna()
            avg_vals = df_sec["avg_rop"].dropna()
            ft_vals  = df_sec["footage"].dropna()
            with c1:
                st.metric("Net ROP Prom.", f"{net_vals.mean():.1f} ft/h" if not net_vals.empty else "—")
                st.metric("Net ROP Máx.",  f"{net_vals.max():.1f} ft/h" if not net_vals.empty else "—")
            with c2:
                st.metric("Avg ROP Prom.", f"{avg_vals.mean():.1f} ft/h" if not avg_vals.empty else "—")
                st.metric("Avg ROP Mín.",  f"{avg_vals.min():.1f} ft/h" if not avg_vals.empty else "—")
            with c3:
                st.metric("Footage Total", f"{ft_vals.sum():,.0f} ft" if not ft_vals.empty else "—")
                st.metric("Footage Prom.", f"{ft_vals.mean():,.0f} ft" if not ft_vals.empty else "—")
            with c4:
                best_idx = net_vals.idxmax() if not net_vals.empty else None
                best_w   = df_sec.loc[best_idx, "well"] if best_idx is not None else "—"
                st.metric("🏆 Mejor pozo", best_w.replace(" TIPO ", "\nTIPO "))
                eff_sec = (net_vals.mean()/avg_vals.mean()*100) if not avg_vals.empty and avg_vals.mean()>0 else 0
                st.metric("Eficiencia", f"{eff_sec:.1f}%")

# ════════════════════════════════════════════
# TAB 2 — POZO COMPLETO
# ════════════════════════════════════════════
with tab2:
    st.markdown("### 🛢 Rendimiento General del Pozo — ROP ponderado × footage")

    # Compute well totals
    totals = []
    for w in selected_wells:
        dfw = df_filt[df_filt["well"] == w]
        t = well_totals(dfw)
        if t:
            totals.append({"well": w, **t})
    df_totals = pd.DataFrame(totals) if totals else pd.DataFrame()

    if not df_totals.empty:
        wells_lbl2 = [w.replace(" TIPO ", "\nTIPO ") for w in df_totals["well"]]

        fig2 = make_subplots(specs=[[{"secondary_y": True}]])

        if show_net:
            fig2.add_trace(go.Bar(
                name="Net ROP pond. (ft/h)", x=wells_lbl2, y=df_totals["net_rop"],
                marker_color="#0000FF", marker_line_width=0,
                text=[f"{v:.1f}" if pd.notna(v) else "" for v in df_totals["net_rop"]],
                textposition="outside",
                textfont=dict(size=16, family="Barlow Condensed", color="#0000AA", weight="bold"),
                offsetgroup=1,
            ), secondary_y=False)

        if show_avg:
            fig2.add_trace(go.Bar(
                name="Avg ROP pond. (ft/h)", x=wells_lbl2, y=df_totals["avg_rop"],
                marker_color="#A6A6A6", marker_line_width=0,
                text=[f"{v:.1f}" if pd.notna(v) else "" for v in df_totals["avg_rop"]],
                textposition="outside",
                textfont=dict(size=14, family="Barlow Condensed", color="#555", weight="bold"),
                offsetgroup=2,
            ), secondary_y=False)

        if show_incl:
            fig2.add_trace(go.Scatter(
                name="Incl. Máx pozo", x=wells_lbl2, y=df_totals["incl_max"],
                mode="lines+markers+text",
                line=dict(color="#FF6666", width=3),
                marker=dict(size=12, color="#FF6666", line=dict(color="white", width=2)),
                text=[f"{v:.1f}°" if pd.notna(v) else "" for v in df_totals["incl_max"]],
                textposition="top center",
                textfont=dict(size=14, family="Barlow Condensed", color="#CC3333", weight="bold"),
                connectgaps=True,
            ), secondary_y=True)

        if show_ftg:
            fig2.add_trace(go.Scatter(
                name="Footage Total (ft)", x=wells_lbl2, y=df_totals["footage"],
                mode="lines+markers+text",
                line=dict(color="#ED7D31", width=3, dash="dot"),
                marker=dict(size=10, symbol="square", color="#ED7D31", line=dict(color="white", width=2)),
                text=[f"{v/1000:.1f}k" if pd.notna(v) else "" for v in df_totals["footage"]],
                textposition="bottom center",
                textfont=dict(size=13, family="Barlow Condensed", color="#C06020", weight="bold"),
                connectgaps=True,
                yaxis="y3",
            ), secondary_y=False)

        fig2.update_layout(
            title=dict(text="<b>Pozo Completo</b>  ·  ROP ponderado por footage · Inclinación máxima · Footage total",
                       font=dict(family="Barlow Condensed", size=22, color="#0D1B2E"), x=0),
            plot_bgcolor="white", paper_bgcolor="white", height=580,
            barmode="group", bargap=0.25, bargroupgap=0.05,
            margin=dict(l=70, r=80, t=70, b=130),
            legend=dict(
                orientation="h", y=-0.24, x=0.5, xanchor="center",
                font=dict(family="Barlow Condensed", size=15),
                bgcolor="rgba(240,244,255,0.9)", bordercolor="#C8D5F0", borderwidth=1,
            ),
        )
        fig2.update_xaxes(tickfont=dict(family="Barlow Condensed", size=15), tickangle=-35)
        fig2.update_yaxes(
            title_text="ROP ponderado (ft/h)",
            title_font=dict(family="Barlow Condensed", size=18, color="#0000AA", weight="bold"),
            tickfont=dict(family="Barlow Condensed", size=15, color="#0000AA"),
            secondary_y=False, rangemode="tozero",
        )
        fig2.update_yaxes(
            title_text="Incl. Máx (°)",
            title_font=dict(family="Barlow Condensed", size=18, color="#BB3333", weight="bold"),
            tickfont=dict(family="Barlow Condensed", size=15, color="#BB3333"),
            ticksuffix="°", secondary_y=True, rangemode="tozero", showgrid=False,
        )
        st.plotly_chart(fig2, use_container_width=True)

        # Totals table
        st.markdown("#### 📋 Resumen por pozo")
        df_show = df_totals.copy()
        df_show.columns = ["Pozo", "Net ROP pond. (ft/h)", "Avg ROP pond. (ft/h)", "Footage Total (ft)", "Incl. Máx (°)"]
        for col in df_show.columns[1:]:
            df_show[col] = df_show[col].apply(lambda x: f"{x:,.2f}" if pd.notna(x) else "—")
        st.dataframe(df_show, use_container_width=True, hide_index=True)

# ════════════════════════════════════════════
# TAB 3 — COMPARATIVA & ANÁLISIS
# ════════════════════════════════════════════
with tab3:
    st.markdown("### 📈 Análisis Comparativo")

    col_a, col_b = st.columns([3, 2])

    with col_a:
        # Heatmap: Net ROP por pozo × sección
        st.markdown("#### 🔥 Heatmap — Net ROP (ft/h) por Pozo × Sección")
        pivot = df_filt.pivot_table(index="well", columns="section", values="net_rop", aggfunc="mean")
        pivot = pivot.reindex(columns=[SECTIONS[k] for k in SECTION_KEYS])
        pivot = pivot.reindex(selected_wells)

        fig_hm = go.Figure(go.Heatmap(
            z=pivot.values,
            x=pivot.columns.tolist(),
            y=[w.replace(" TIPO ", "\nTIPO ") for w in pivot.index.tolist()],
            colorscale=[[0, "#EFF3FF"], [0.5, "#2B58A1"], [1, "#0000FF"]],
            text=[[f"{v:.1f}" if pd.notna(v) else "—" for v in row] for row in pivot.values],
            texttemplate="%{text}",
            textfont=dict(family="Barlow Condensed", size=14, color="white"),
            showscale=True,
            colorbar=dict(title=dict(text="ft/h", font=dict(size=13, family="Barlow Condensed"))),
        ))
        fig_hm.update_layout(
            height=420, plot_bgcolor="white", paper_bgcolor="white",
            margin=dict(l=130, r=30, t=40, b=60),
            xaxis=dict(tickfont=dict(family="Barlow Condensed", size=13), tickangle=-30),
            yaxis=dict(tickfont=dict(family="Barlow Condensed", size=12)),
        )
        st.plotly_chart(fig_hm, use_container_width=True)

    with col_b:
        # Box plot Net ROP por sección
        st.markdown("#### 📦 Distribución Net ROP por Sección")
        df_valid = df_filt.dropna(subset=["net_rop"])
        fig_box = go.Figure()
        for sk in SECTION_KEYS:
            vals = df_valid[df_valid["sec_key"]==sk]["net_rop"]
            if not vals.empty:
                fig_box.add_trace(go.Box(
                    y=vals, name=SECTIONS[sk],
                    marker_color=SECTION_COLORS[sk],
                    boxpoints="all", jitter=0.3, pointpos=-1.8,
                    marker=dict(size=8),
                    line=dict(width=2),
                ))
        fig_box.update_layout(
            height=420, showlegend=False,
            plot_bgcolor="white", paper_bgcolor="white",
            margin=dict(l=60, r=20, t=40, b=60),
            yaxis=dict(
                title="Net ROP (ft/h)",
                title_font=dict(family="Barlow Condensed", size=16, color="#0000AA"),
                tickfont=dict(family="Barlow Condensed", size=13),
            ),
            xaxis=dict(tickfont=dict(family="Barlow Condensed", size=12), tickangle=-25),
        )
        st.plotly_chart(fig_box, use_container_width=True)

    # Scatter: Net ROP vs Footage
    st.markdown("#### ⚡ Net ROP vs Footage — correlación por sección")
    df_scatter = df_filt.dropna(subset=["net_rop","footage"])
    fig_sc = px.scatter(
        df_scatter, x="footage", y="net_rop",
        color="section", symbol="section",
        hover_data=["well"],
        trendline="ols",
        color_discrete_sequence=list(SECTION_COLORS.values()),
        labels={"footage": "Footage (ft)", "net_rop": "Net ROP (ft/h)", "section": "Sección"},
    )
    fig_sc.update_traces(marker=dict(size=13, line=dict(color="white", width=1.5)))
    fig_sc.update_layout(
        height=420, plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(l=70, r=20, t=40, b=60),
        xaxis=dict(
            title_font=dict(family="Barlow Condensed", size=17, color="#C06020"),
            tickfont=dict(family="Barlow Condensed", size=14),
        ),
        yaxis=dict(
            title_font=dict(family="Barlow Condensed", size=17, color="#0000AA"),
            tickfont=dict(family="Barlow Condensed", size=14),
        ),
        legend=dict(font=dict(family="Barlow Condensed", size=13)),
    )
    st.plotly_chart(fig_sc, use_container_width=True)

    # Auto analysis
    st.markdown("#### 🤖 Análisis Automático")
    best_sec_net = df_filt.groupby("section")["net_rop"].mean().idxmax() if not df_filt["net_rop"].isna().all() else "—"
    best_well_global = df_filt.loc[df_filt["net_rop"].idxmax(), "well"] if not df_filt["net_rop"].isna().all() else "—"
    worst_sec = df_filt.groupby("section")["net_rop"].mean().idxmin() if not df_filt["net_rop"].isna().all() else "—"
    tipo_s_avg = df_filt[df_filt["well"].str.contains("TIPO S")]["net_rop"].mean()
    tipo_j_avg = df_filt[df_filt["well"].str.contains("TIPO J")]["net_rop"].mean()
    winner_type = "TIPO S" if tipo_s_avg > tipo_j_avg else "TIPO J"

    st.markdown(f"""
    <div class="analysis-box">
      <div class="analysis-title">🔍 Insights automáticos — {field_name}</div>
      <div class="analysis-item">🏆 <b>Mejor sección (Net ROP prom.):</b> {best_sec_net}</div>
      <div class="analysis-item">🚀 <b>Pozo con mayor Net ROP:</b> {best_well_global}</div>
      <div class="analysis-item">⚠️ <b>Sección con menor Net ROP prom.:</b> {worst_sec}</div>
      <div class="analysis-item">🔩 <b>Tipo de pozo más eficiente:</b> {winner_type} 
        — TIPO S: {tipo_s_avg:.1f} ft/h vs TIPO J: {tipo_j_avg:.1f} ft/h</div>
      <div class="analysis-item">📊 <b>Pozos analizados:</b> {len(selected_wells)} de {len(all_wells)} totales</div>
      <div class="analysis-item">📏 <b>Footage total acumulado:</b> {df_filt['footage'].sum():,.0f} ft 
        ({df_filt['footage'].sum()/5280:.1f} miles)</div>
    </div>
    """, unsafe_allow_html=True)

# ════════════════════════════════════════════
# TAB 4 — EDITABLE DATA TABLE
# ════════════════════════════════════════════
with tab4:
    st.markdown("### 📋 Tabla de Datos — Editable")
    st.info("💡 Puedes editar los valores directamente en la tabla. Los cambios se reflejan en las gráficas.", icon="✏️")

    # Section filter for table
    sec_tbl = st.selectbox(
        "Filtrar por sección",
        ["Todas las secciones"] + list(SECTIONS.values()),
        key="tbl_sec"
    )

    df_tbl = df_filt.copy()
    if sec_tbl != "Todas las secciones":
        df_tbl = df_tbl[df_tbl["section"] == sec_tbl]

    df_tbl_show = df_tbl[[
        "well", "section", "net_rop", "avg_rop", "footage", "incl_in", "incl_max", "incl_out"
    ]].rename(columns={
        "well": "Pozo", "section": "Sección",
        "net_rop": "Net ROP (ft/h)", "avg_rop": "Avg ROP (ft/h)",
        "footage": "Footage (ft)",
        "incl_in": "Incl. In (°)", "incl_max": "Incl. Máx (°)", "incl_out": "Incl. Out (°)"
    })

    edited_df = st.data_editor(
        df_tbl_show,
        use_container_width=True,
        hide_index=True,
        num_rows="dynamic",
        column_config={
            "Net ROP (ft/h)": st.column_config.NumberColumn(format="%.2f", min_value=0),
            "Avg ROP (ft/h)": st.column_config.NumberColumn(format="%.2f", min_value=0),
            "Footage (ft)":   st.column_config.NumberColumn(format="%.0f", min_value=0),
            "Incl. In (°)":   st.column_config.NumberColumn(format="%.2f"),
            "Incl. Máx (°)":  st.column_config.NumberColumn(format="%.2f"),
            "Incl. Out (°)":  st.column_config.NumberColumn(format="%.2f"),
        }
    )

    # Summary stats below table
    st.markdown("##### 📊 Resumen estadístico")
    num_cols = ["Net ROP (ft/h)", "Avg ROP (ft/h)", "Footage (ft)", "Incl. In (°)"]
    avail = [c for c in num_cols if c in edited_df.columns]
    st.dataframe(
        edited_df[avail].describe().round(2).rename(index={
            "count": "Conteo", "mean": "Promedio", "std": "Desv. Estándar",
            "min": "Mínimo", "25%": "P25", "50%": "Mediana", "75%": "P75", "max": "Máximo"
        }),
        use_container_width=True
    )

# ════════════════════════════════════════════
# TAB 5 — EXPORT
# ════════════════════════════════════════════
with tab5:
    st.markdown("### 📤 Exportar Datos")

    col_e1, col_e2 = st.columns(2)

    with col_e1:
        st.markdown("#### 📊 Exportar a Excel")
        st.markdown("Descarga todos los datos en formato Excel con múltiples hojas.")

        if st.button("⬇️ Descargar Excel completo", type="primary"):
            output = io.BytesIO()
            with pd.ExcelWriter(output, engine="openpyxl") as writer:
                # Sheet 1: All data
                df_export = df_filt.rename(columns={
                    "well": "Pozo", "section": "Sección", "sec_key": "Código",
                    "net_rop": "Net ROP (ft/h)", "avg_rop": "Avg ROP (ft/h)",
                    "footage": "Footage (ft)",
                    "incl_in": "Incl. In (°)", "incl_max": "Incl. Máx (°)", "incl_out": "Incl. Out (°)"
                })
                df_export.to_excel(writer, sheet_name="Datos Completos", index=False)

                # Sheet 2: per section
                for sk, slbl in SECTIONS.items():
                    df_s = df_filt[df_filt["sec_key"]==sk].drop(columns=["sec_key"])
                    if not df_s.empty:
                        df_s.to_excel(writer, sheet_name=slbl[:31], index=False)

                # Sheet 3: totals
                if not df_totals.empty:
                    df_totals.to_excel(writer, sheet_name="Pozo Completo", index=False)

                # Sheet 4: KPIs
                kpi_df = pd.DataFrame([{
                    "Campo": field_name,
                    "Pozos analizados": len(selected_wells),
                    "Footage total (ft)": df_filt["footage"].sum(),
                    "Mejor Net ROP (ft/h)": df_filt["net_rop"].max(),
                    "Net ROP promedio (ft/h)": df_filt["net_rop"].mean(),
                    "Eficiencia (%)": kpis["eff"],
                    "Fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
                }])
                kpi_df.to_excel(writer, sheet_name="KPIs", index=False)

            st.download_button(
                label="📥 Descargar SACHA_Performance.xlsx",
                data=output.getvalue(),
                file_name=f"{field_name}_Drilling_Performance_{datetime.now().strftime('%Y%m%d')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )

    with col_e2:
        st.markdown("#### 📄 Exportar a CSV")
        st.markdown("Descarga los datos filtrados en formato CSV.")

        sec_csv = st.selectbox(
            "Sección para CSV",
            ["Todas"] + list(SECTIONS.values()),
            key="csv_sec"
        )
        df_csv = df_filt if sec_csv == "Todas" else df_filt[df_filt["section"]==sec_csv]

        csv_data = df_csv.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Descargar CSV",
            data=csv_data,
            file_name=f"{field_name}_{sec_csv.replace(' ','_')}_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            type="primary",
        )

        st.markdown("---")
        st.markdown("#### 📋 Vista previa de exportación")
        st.dataframe(df_csv.head(10), use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("#### 📊 Reporte de KPIs")
    kpi_data = {
        "Indicador": [
            "Campo", "Pozos analizados", "Footage total",
            "Mejor Net ROP", "Net ROP promedio", "Eficiencia",
            "Mejor tipo de pozo", "Fecha de reporte"
        ],
        "Valor": [
            field_name, f"{len(selected_wells)} pozos",
            f"{df_filt['footage'].sum():,.0f} ft",
            f"{kpis['best_net']:.1f} ft/h ({kpis['best_well']})" if kpis['best_net'] else "—",
            f"{kpis['avg_net']:.1f} ft/h" if not np.isnan(kpis['avg_net']) else "—",
            f"{kpis['eff']:.1f}%",
            "TIPO S" if kpis['tipo_s'] > kpis['tipo_j'] else "TIPO J",
            datetime.now().strftime("%d/%m/%Y %H:%M"),
        ]
    }
    st.dataframe(pd.DataFrame(kpi_data), use_container_width=True, hide_index=True)
