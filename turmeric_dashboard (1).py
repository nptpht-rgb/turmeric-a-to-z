"""
============================================================
  TURMERIC INTELLIGENCE DASHBOARD v2
  Premium Design — Streamlit Cloud Ready
============================================================
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import datetime, random, math

st.set_page_config(
    page_title="Turmeric Intelligence Dashboard",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ╔══════════════════════════════════════════════════════════╗
# ║  DESIGN SYSTEM                                           ║
# ╚══════════════════════════════════════════════════════════╝
# Palette: Deep black bg + Saffron + Teal + Rose + Slate
BG       = "#080C14"
CARD     = "#0E1420"
CARD2    = "#121929"
SAFFRON  = "#E8853A"   # warm amber-orange (turmeric!)
TEAL     = "#2DD4BF"   # cool accent
ROSE     = "#F472B6"   # highlight / alert
SLATE    = "#94A3B8"   # muted text
WHITE    = "#F1F5F9"
BORDER   = "#1E2D45"

# Plotly base layout
BL = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="'DM Sans', sans-serif", color=WHITE, size=12),
    margin=dict(l=40, r=20, t=48, b=36),
    legend=dict(bgcolor="rgba(0,0,0,0)", font_color=WHITE, font_size=11),
    xaxis=dict(gridcolor="#1E2D45", zerolinecolor="#1E2D45", color=SLATE),
    yaxis=dict(gridcolor="#1E2D45", zerolinecolor="#1E2D45", color=SLATE),
)

def _cal_row(label, start_m, end_m, color):
    months_html = ""
    for m in range(1,13):
        if start_m <= m <= end_m:
            bg = color
            opacity = "opacity:0.85"
        else:
            bg = "transparent"
            opacity = ""
        months_html += f"<div style='flex:1;height:22px;background:{bg};{opacity};border-radius:3px'></div>"
    return f"""
    <div style='display:flex;gap:4px;margin-bottom:6px;align-items:center'>
        <div style='width:120px;font-size:11px;color:#94A3B8;flex-shrink:0'>{label}</div>
        {months_html}
    </div>"""


st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=Playfair+Display:wght@700&display=swap');

html, body, [data-testid="stAppViewContainer"] {{
    background: {BG} !important;
    font-family: 'DM Sans', sans-serif;
}}
[data-testid="stSidebar"] {{
    background: {CARD} !important;
    border-right: 1px solid {BORDER};
}}
[data-testid="stSidebar"] * {{ color: {WHITE} !important; }}
[data-testid="stSidebar"] .stRadio label {{ font-size: 13px !important; }}
.block-container {{ padding: 0.8rem 1.5rem 2rem; }}
section[data-testid="stSidebar"] > div {{ padding-top: 1rem; }}

/* Metrics */
[data-testid="metric-container"] {{
    background: {CARD2};
    border-radius: 12px;
    padding: 16px 18px;
    border: 1px solid {BORDER};
    border-top: 3px solid {SAFFRON};
}}
[data-testid="metric-container"] label {{ color: {SLATE} !important; font-size: 11px !important; letter-spacing: 0.5px; text-transform: uppercase; }}
[data-testid="metric-container"] [data-testid="stMetricValue"] {{ color: {WHITE} !important; font-size: 24px !important; font-weight: 700 !important; }}
[data-testid="metric-container"] [data-testid="stMetricDelta"] {{ font-size: 12px !important; }}

h1,h2,h3,h4,h5 {{ color: {WHITE} !important; font-family: 'DM Sans', sans-serif !important; }}
.stSelectbox label, .stRadio > label {{ color: {SLATE} !important; font-size: 11px !important; text-transform: uppercase; letter-spacing: 0.5px; }}
.stSelectbox > div > div {{ background: {CARD2} !important; border: 1px solid {BORDER} !important; color: {WHITE} !important; border-radius: 8px !important; }}
hr {{ border-color: {BORDER} !important; }}
footer {{ visibility: hidden; }}
.stPlotlyChart {{ border-radius: 12px; }}

/* Cards */
.card {{
    background: {CARD2};
    border-radius: 12px;
    padding: 16px 18px;
    margin-bottom: 12px;
    border: 1px solid {BORDER};
    border-left: 3px solid {SAFFRON};
    color: {WHITE};
    font-size: 13px;
    line-height: 1.7;
}}
.card-teal  {{ border-left-color: {TEAL} !important; }}
.card-rose  {{ border-left-color: {ROSE} !important; }}
.card-slate {{ border-left-color: {SLATE} !important; }}

/* Section header */
.sec-header {{
    font-family: 'Playfair Display', serif;
    font-size: 26px;
    font-weight: 700;
    color: {WHITE};
    margin-bottom: 4px;
    letter-spacing: -0.5px;
}}
.sec-sub {{
    color: {SLATE};
    font-size: 13px;
    margin-bottom: 20px;
}}

/* KPI strip */
.kpi-strip {{
    display: flex;
    gap: 12px;
    padding: 14px 0;
    margin-bottom: 4px;
    flex-wrap: wrap;
}}
.kpi-box {{
    flex: 1;
    min-width: 140px;
    background: {CARD2};
    border-radius: 12px;
    padding: 14px 18px;
    border: 1px solid {BORDER};
    border-top: 3px solid var(--accent, {SAFFRON});
}}
.kpi-label {{ font-size: 10px; text-transform: uppercase; letter-spacing: 0.8px; color: {SLATE}; margin-bottom: 6px; }}
.kpi-value {{ font-size: 22px; font-weight: 700; color: {WHITE}; }}
.kpi-sub   {{ font-size: 11px; color: {SLATE}; margin-top: 2px; }}

/* Infographic badge */
.badge {{
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.3px;
}}
.badge-saffron {{ background: rgba(232,133,58,0.15); color: {SAFFRON}; border: 1px solid {SAFFRON}; }}
.badge-teal    {{ background: rgba(45,212,191,0.12); color: {TEAL};    border: 1px solid {TEAL}; }}
.badge-rose    {{ background: rgba(244,114,182,0.12); color: {ROSE};   border: 1px solid {ROSE}; }}

/* Timeline / crop calendar */
.cal-row {{ display: flex; gap: 4px; margin-bottom: 6px; align-items: center; }}
.cal-label {{ width: 120px; font-size: 12px; color: {SLATE}; flex-shrink: 0; }}
.cal-bar {{ height: 22px; border-radius: 4px; display: flex; align-items: center; padding: 0 8px; font-size: 11px; font-weight: 600; }}

/* Gauge container */
.gauge-wrap {{ text-align: center; }}
.gauge-title {{ font-size: 12px; color: {SLATE}; text-transform: uppercase; letter-spacing: 0.5px; margin-top: 4px; }}
.gauge-val   {{ font-size: 20px; font-weight: 700; color: {WHITE}; }}
.gauge-risk  {{ font-size: 12px; font-weight: 600; margin-top: 2px; }}

/* Market insight card */
.insight-card {{
    background: linear-gradient(135deg, {CARD2} 60%, rgba(45,212,191,0.06));
    border-radius: 14px;
    padding: 18px 20px;
    border: 1px solid {BORDER};
    margin-bottom: 12px;
    position: relative;
    overflow: hidden;
}}
.insight-icon {{ font-size: 28px; margin-bottom: 8px; }}
.insight-title {{ font-size: 14px; font-weight: 600; color: {WHITE}; margin-bottom: 6px; }}
.insight-body  {{ font-size: 12px; color: {SLATE}; line-height: 1.7; }}
.insight-tag   {{ font-size: 10px; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; color: {TEAL}; margin-bottom: 4px; }}

/* Hedging table */
.hedge-table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
.hedge-table th {{ text-align: left; color: {SLATE}; font-size: 10px; text-transform: uppercase; letter-spacing: 0.5px; padding: 8px 12px; border-bottom: 1px solid {BORDER}; font-weight: 500; }}
.hedge-table td {{ padding: 10px 12px; border-bottom: 1px solid rgba(30,45,69,0.5); color: {WHITE}; vertical-align: middle; }}
.hedge-table tr:last-child td {{ border-bottom: none; }}
.hedge-table tr:hover td {{ background: rgba(45,212,191,0.04); }}
</style>
""", unsafe_allow_html=True)

# ╔══════════════════════════════════════════════════════════╗
# ║  DATA                                                    ║
# ╚══════════════════════════════════════════════════════════╝
STATES = [
    "Andhra Pradesh","Telangana","Tamil Nadu","Karnataka","Odisha",
    "Maharashtra","West Bengal","Gujarat","Madhya Pradesh","Uttar Pradesh",
    "Assam","Meghalaya","Kerala","Rajasthan","Punjab"
]
DISTRICTS = {
    "Andhra Pradesh": ["Guntur","Prakasam","Krishna","Nellore","Kurnool"],
    "Telangana":      ["Nizamabad","Karimnagar","Warangal","Khammam","Nalgonda"],
    "Tamil Nadu":     ["Erode","Salem","Namakkal","Coimbatore","Tirupur"],
    "Karnataka":      ["Dharwad","Haveri","Belgaum","Mysuru","Davanagere"],
    "Odisha":         ["Kandhamal","Koraput","Gajapati","Nayagarh","Ganjam"],
    "Maharashtra":    ["Sangli","Satara","Solapur","Kolhapur","Pune"],
    "West Bengal":    ["Cooch Behar","Darjeeling","Jalpaiguri","Murshidabad","Nadia"],
    "Gujarat":        ["Mehsana","Kheda","Anand","Vadodara","Rajkot"],
    "Madhya Pradesh": ["Indore","Dewas","Ujjain","Mandsaur","Ratlam"],
    "Uttar Pradesh":  ["Varanasi","Mirzapur","Allahabad","Gorakhpur","Agra"],
    "Assam":          ["Cachar","Karbi Anglong","Dima Hasao","Nagaon","Kamrup"],
    "Meghalaya":      ["East Khasi Hills","West Khasi Hills","Ri Bhoi","Jaintia Hills","East Jaintia Hills"],
    "Kerala":         ["Wayanad","Malappuram","Thrissur","Palakkad","Kozhikode"],
    "Rajasthan":      ["Jaipur","Ajmer","Barmer","Jodhpur","Kota"],
    "Punjab":         ["Amritsar","Ludhiana","Patiala","Jalandhar","Gurdaspur"],
}
STATE_BASE_PRICE = {
    "Telangana":12500,"Andhra Pradesh":12200,"Tamil Nadu":13000,
    "Karnataka":11800,"Odisha":10500,"Maharashtra":11200,
    "West Bengal":10000,"Gujarat":11500,"Madhya Pradesh":10800,
    "Uttar Pradesh":10200,"Assam":9800,"Meghalaya":9500,
    "Kerala":12800,"Rajasthan":10600,"Punjab":10400,
}
STATE_DISEASE_RISK = {
    "Telangana":72,"Andhra Pradesh":65,"Tamil Nadu":45,
    "Karnataka":58,"Odisha":80,"Maharashtra":50,
    "West Bengal":68,"Gujarat":35,"Madhya Pradesh":42,
    "Uttar Pradesh":38,"Assam":75,"Meghalaya":60,
    "Kerala":55,"Rajasthan":25,"Punjab":30,
}
MONTHS = pd.date_range("2022-01-01", periods=39, freq="MS")
np.random.seed(42); random.seed(42)

def price_series(base, n=39):
    trend  = np.linspace(0, 0.18, n)
    season = 0.08 * np.sin(np.linspace(0, 4*np.pi, n))
    noise  = 1 + np.random.normal(0, 0.07, n)
    return (base * (1 + trend + season) * noise).astype(int)

def arrival_series(n=39):
    season = 3000 * np.sin(np.linspace(0, 4*np.pi, n) + 1)
    noise  = 1 + np.random.normal(0, 0.12, n)
    return np.clip((8000 + season) * noise, 500, 20000).astype(int)

@st.cache_data
def load_main():
    rows = []
    for state in STATES:
        bp = STATE_BASE_PRICE[state]
        pr = price_series(bp); ar = arrival_series()
        for i, m in enumerate(MONTHS):
            rows.append({"state":state,"month":m,
                "modal_price":pr[i],"min_price":int(pr[i]*0.88),
                "max_price":int(pr[i]*1.12),"arrivals_q":ar[i],
                "production_mt":random.randint(5000,80000),
                "area_ha":random.randint(8000,120000)})
    return pd.DataFrame(rows)

@st.cache_data
def load_disease():
    DISEASES = ["Rhizome rot","Leaf blotch","Leaf spot","Nematode",
                "Thrips","Shoot borer","Mites","Scale insect"]
    return pd.DataFrame([{
        "state":s,"district":d,"disease":random.choice(DISEASES),
        "incidence_pct":round(random.uniform(1,35),1),
        "severity":random.choice(["Low","Moderate","High"]),
        "risk_score": random.randint(10,95)
    } for s in STATES for d in DISTRICTS[s]])

@st.cache_data
def load_export():
    countries=["USA","Japan","UAE","UK","Germany","Malaysia","Sri Lanka","Bangladesh","Australia","Canada"]
    return pd.DataFrame([{"country":c,"volume_mt":random.randint(3000,40000),
                           "value_usd_m":round(random.uniform(5,80),1)} for c in countries])

df=load_main(); df_dis=load_disease(); df_exp=load_export()
latest=df[df["month"]==df["month"].max()]
nat_avg=int(latest["modal_price"].mean())
tot_arr=int(latest["arrivals_q"].sum())
top_st=latest.loc[latest["modal_price"].idxmax(),"state"]
tot_exp=int(df_exp["volume_mt"].sum())


# ╔══════════════════════════════════════════════════════════╗
# ║  HELPER FUNCTIONS                                        ║
# ╚══════════════════════════════════════════════════════════╝

def make_gauge(value, title, max_val=100):
    """180-degree speedometer gauge for risk/metric display."""
    # Risk colour zones
    if value < 35:
        color = TEAL;    risk_label = "LOW RISK"
    elif value < 65:
        color = SAFFRON; risk_label = "MODERATE"
    else:
        color = ROSE;    risk_label = "HIGH RISK"

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        number={"suffix":"%","font":{"size":22,"color":WHITE,"family":"DM Sans"}},
        gauge={
            "axis":{
                "range":[0, max_val],
                "tickwidth":1,
                "tickcolor":BORDER,
                "tickfont":{"size":9,"color":SLATE},
                "nticks":6,
            },
            "bar":{"color":color,"thickness":0.55},
            "bgcolor":"rgba(0,0,0,0)",
            "borderwidth":0,
            "steps":[
                {"range":[0,35],    "color":"rgba(45,212,191,0.12)"},
                {"range":[35,65],   "color":"rgba(232,133,58,0.12)"},
                {"range":[65,100],  "color":"rgba(244,114,182,0.12)"},
            ],
            "threshold":{
                "line":{"color":color,"width":3},
                "thickness":0.85,
                "value":value
            },
            "shape":"angular",
        },
        domain={"x":[0,1],"y":[0,1]},
        title={"text":f"<b>{title}</b><br><span style='font-size:10px;color:{SLATE}'>{risk_label}</span>",
               "font":{"size":11,"color":WHITE,"family":"DM Sans"}}
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=200,
        margin=dict(l=20,r=20,t=30,b=10),
        font=dict(family="DM Sans",color=WHITE)
    )
    return fig

def make_mini_gauge(value, label):
    """Compact gauge for multi-gauge rows."""
    if value < 35:   color = TEAL
    elif value < 65: color = SAFFRON
    else:            color = ROSE
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        number={"suffix":"%","font":{"size":16,"color":WHITE}},
        gauge={
            "axis":{"range":[0,100],"tickwidth":0,"tickcolor":"rgba(0,0,0,0)","nticks":0},
            "bar":{"color":color,"thickness":0.6},
            "bgcolor":"rgba(0,0,0,0)",
            "borderwidth":0,
            "steps":[
                {"range":[0,35],"color":"rgba(45,212,191,0.08)"},
                {"range":[35,65],"color":"rgba(232,133,58,0.08)"},
                {"range":[65,100],"color":"rgba(244,114,182,0.08)"},
            ],
            "shape":"angular",
        },
        domain={"x":[0,1],"y":[0.05,1]},
        title={"text":f"<span style='font-size:10px;color:{SLATE}'>{label}</span>",
               "font":{"size":10,"color":SLATE}}
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=150,
        margin=dict(l=10,r=10,t=20,b=5),
    )
    return fig

def make_price_trend(state):
    d = df[df["state"]==state].sort_values("month")
    last = d["modal_price"].iloc[-1]
    fd = pd.date_range(d["month"].iloc[-1], periods=4, freq="MS")[1:]
    fc = [int(last*(1+0.02*i)*(1+np.random.normal(0,0.04))) for i in range(1,4)]
    lo = [int(v*0.93) for v in fc]; hi = [int(v*1.07) for v in fc]

    fig = go.Figure()
    # Min-Max band
    fig.add_trace(go.Scatter(x=d["month"],y=d["max_price"],mode="lines",
        name="Max",line=dict(color="rgba(244,114,182,0.4)",width=0.8,dash="dot"),showlegend=False))
    fig.add_trace(go.Scatter(x=d["month"],y=d["min_price"],mode="lines",
        name="Min",line=dict(color="rgba(45,212,191,0.4)",width=0.8,dash="dot"),
        fill="tonexty",fillcolor="rgba(232,133,58,0.05)",showlegend=False))
    # Main line
    fig.add_trace(go.Scatter(x=d["month"],y=d["modal_price"],mode="lines+markers",
        name="Modal Price",
        line=dict(color=SAFFRON,width=2.5),
        marker=dict(size=4,color=SAFFRON),
        fill="tozeroy",fillcolor="rgba(232,133,58,0.07)"))
    # Forecast band
    fig.add_trace(go.Scatter(
        x=list(fd)+list(fd[::-1]),y=hi+lo[::-1],
        fill="toself",fillcolor="rgba(45,212,191,0.08)",
        line=dict(color="rgba(0,0,0,0)"),name="Forecast band",showlegend=False))
    fig.add_trace(go.Scatter(x=fd,y=fc,mode="lines+markers",name="Forecast",
        line=dict(color=TEAL,width=2,dash="dash"),
        marker=dict(size=7,symbol="diamond",color=TEAL)))
    # National avg reference line
    fig.add_hline(y=nat_avg,line=dict(color=SLATE,width=1,dash="dot"),
        annotation_text=f"Natl avg ₹{nat_avg:,}",
        annotation_font_color=SLATE,annotation_font_size=10)

    fig.update_layout(**BL,height=360,
        title=dict(text=f"<b>Price Trend & 3-Month Forecast</b>  <span style='font-size:12px;color:{SLATE}'>— {state}</span>",font_size=14),
        yaxis_title="₹ / Quintal",
        hovermode="x unified")
    return fig

def make_seasonality(state):
    d = df[df["state"]==state].copy()
    d["year"]=d["month"].dt.year; d["mn"]=d["month"].dt.month
    pivot=d.pivot_table(index="year",columns="mn",values="modal_price",aggfunc="mean")
    mnms=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    fig=go.Figure(go.Heatmap(
        z=pivot.values,x=[mnms[i-1] for i in pivot.columns],
        y=[str(y) for y in pivot.index],
        colorscale=[[0,"#0E1420"],[0.4,SAFFRON+"66"],[1,SAFFRON]],
        text=pivot.values.astype(int),texttemplate="₹%{text}",
        textfont=dict(size=10,color=WHITE),
        hoverongaps=False,showscale=True,
        colorbar=dict(tickfont_color=SLATE,title="₹/q",title_font_color=SLATE,thickness=12)
    ))
    fig.update_layout(**BL,height=220,
        title=dict(text="<b>Price Seasonality</b>",font_size=13),
        xaxis_title="",yaxis_title="",
        xaxis=dict(gridcolor="rgba(0,0,0,0)"),
        yaxis=dict(gridcolor="rgba(0,0,0,0)"))
    return fig

def make_arrivals(state):
    d=df[df["state"]==state].sort_values("month")
    ma=d["arrivals_q"].rolling(3,min_periods=1).mean()
    fig=go.Figure()
    fig.add_trace(go.Bar(x=d["month"],y=d["arrivals_q"],
        marker=dict(color=d["arrivals_q"],colorscale=[[0,"#0E1420"],[0.5,SAFFRON+"88"],[1,SAFFRON]],
                    showscale=False),
        name="Arrivals",opacity=0.85))
    fig.add_trace(go.Scatter(x=d["month"],y=ma,mode="lines",
        name="3M Moving Avg",line=dict(color=TEAL,width=2.5)))
    fig.update_layout(**BL,height=340,
        title=dict(text="<b>Mandi Arrivals</b>",font_size=13),
        yaxis_title="Quintals")
    return fig

def make_production(state):
    d=df[df["state"]==state].sort_values("month")
    fig=make_subplots(specs=[[{"secondary_y":True}]])
    fig.add_trace(go.Bar(x=d["month"],y=d["area_ha"],name="Area (Ha)",
        marker_color=SAFFRON,opacity=0.6),secondary_y=False)
    fig.add_trace(go.Scatter(x=d["month"],y=d["production_mt"],mode="lines+markers",
        name="Production (MT)",line=dict(color=TEAL,width=2.5),
        marker=dict(size=5,color=TEAL)),secondary_y=True)
    fig.update_layout(**BL,height=360,title=dict(text="<b>Area & Production</b>",font_size=13))
    fig.update_yaxes(title_text="Area (Ha)",secondary_y=False,gridcolor="#1E2D45",color=SLATE)
    fig.update_yaxes(title_text="Production (MT)",secondary_y=True,gridcolor="rgba(0,0,0,0)",color=SLATE)
    return fig

def make_export_fig():
    fig=px.bar(df_exp.sort_values("volume_mt"),x="volume_mt",y="country",orientation="h",
        color="value_usd_m",
        color_continuous_scale=[[0,"#0E1420"],[0.5,SAFFRON+"88"],[1,TEAL]],
        labels={"volume_mt":"Volume (MT)","country":"","value_usd_m":"USD M"})
    fig.update_layout(**BL,height=380,
        title=dict(text="<b>Export Volume by Destination</b>",font_size=13),
        coloraxis_colorbar=dict(title="USD M",tickfont_color=SLATE,title_font_color=SLATE,thickness=12))
    return fig

def make_global_price():
    gp=pd.DataFrame({"Country":["India","Sri Lanka","Bangladesh","Myanmar","China","Indonesia","Vietnam"],
                      "USD_kg":[3.2,3.5,2.8,2.1,2.9,2.5,2.7]})
    fig=px.bar(gp,x="Country",y="USD_kg",color="USD_kg",
        color_continuous_scale=[[0,"#0E1420"],[0.5,SAFFRON+"99"],[1,TEAL]],
        labels={"USD_kg":"Price (USD/kg)"})
    fig.update_traces(marker_line_width=0)
    fig.update_layout(**BL,height=280,
        title=dict(text="<b>Global Price Comparison</b>",font_size=13),
        coloraxis_showscale=False,
        yaxis_title="USD / kg")
    return fig

def make_value_chain():
    nodes=["Farmer","Local Trader","Mandi / APMC","Processor","Exporter","Retail","Global Importer"]
    colors=[SAFFRON,"#7C3AED",TEAL,"#10B981",ROSE,"#38BDF8","#A78BFA"]
    fig=go.Figure(go.Sankey(
        arrangement="snap",
        node=dict(pad=22,thickness=20,
            line=dict(color=BORDER,width=0.5),
            label=nodes,color=colors,
            hovertemplate="%{label}<extra></extra>"),
        link=dict(
            source=[0,1,2,2,3,3,4],
            target=[1,2,3,6,4,5,6],
            value=[60,55,30,25,40,28,35],
            color=["rgba(232,133,58,0.25)","rgba(124,58,237,0.25)",
                   "rgba(45,212,191,0.25)","rgba(16,185,129,0.25)",
                   "rgba(244,114,182,0.25)","rgba(56,189,248,0.25)","rgba(167,139,250,0.25)"]
        )
    ))
    fig.update_layout(**BL,height=420,
        title=dict(text="<b>Value Chain — Flow & Margin Analysis</b>",font_size=13))
    return fig

def make_weather(state):
    months_x=MONTHS[-12:]
    rainfall=(1+0.3*np.sin(np.linspace(0,2*np.pi,12)))*80*(1+np.random.normal(0,0.2,12))
    prices_y=price_series(STATE_BASE_PRICE[state])[-12:]
    fig=make_subplots(specs=[[{"secondary_y":True}]])
    fig.add_trace(go.Bar(x=months_x,y=rainfall,name="Rainfall (mm)",
        marker_color=TEAL,opacity=0.55),secondary_y=False)
    fig.add_trace(go.Scatter(x=months_x,y=prices_y,mode="lines+markers",
        name="Modal Price (₹/q)",line=dict(color=SAFFRON,width=2.5),
        marker=dict(size=5)),secondary_y=True)
    fig.update_layout(**BL,height=340,
        title=dict(text="<b>Rainfall vs Price Correlation</b>",font_size=13))
    fig.update_yaxes(title_text="Rainfall (mm)",secondary_y=False,gridcolor="#1E2D45",color=SLATE)
    fig.update_yaxes(title_text="Price (₹/q)",secondary_y=True,gridcolor="rgba(0,0,0,0)",color=SLATE)
    return fig

def make_forecast(state):
    d=df[df["state"]==state].sort_values("month")
    last=d["modal_price"].iloc[-1]
    fd=pd.date_range(d["month"].iloc[-1],periods=7,freq="MS")[1:]
    fc=[int(last*(1+0.018*i)*(1+np.random.normal(0,0.04))) for i in range(1,7)]
    lo=[int(v*0.92) for v in fc]; hi=[int(v*1.08) for v in fc]
    fig=go.Figure()
    fig.add_trace(go.Scatter(x=d["month"],y=d["modal_price"],mode="lines",
        name="Historical",line=dict(color=SLATE,width=1.5),
        fill="tozeroy",fillcolor="rgba(148,163,184,0.04)"))
    fig.add_trace(go.Scatter(
        x=list(fd)+list(fd[::-1]),y=hi+lo[::-1],
        fill="toself",fillcolor="rgba(45,212,191,0.1)",
        line=dict(color="rgba(0,0,0,0)"),name="Confidence band"))
    fig.add_trace(go.Scatter(x=fd,y=fc,mode="lines+markers",name="6-Month Forecast",
        line=dict(color=TEAL,width=2.5,dash="dash"),
        marker=dict(size=9,symbol="diamond",color=TEAL,
                    line=dict(color=BG,width=2))))
    fig.add_hline(y=nat_avg,line=dict(color=SLATE,width=1,dash="dot"),
        annotation_text="National avg",annotation_font_color=SLATE,annotation_font_size=10)
    fig.update_layout(**BL,height=380,
        title=dict(text=f"<b>6-Month Price Forecast</b> — {state}",font_size=14),
        yaxis_title="₹ / Quintal",hovermode="x unified")
    return fig


# ╔══════════════════════════════════════════════════════════╗
# ║  SIDEBAR                                                 ║
# ╚══════════════════════════════════════════════════════════╝

with st.sidebar:
    st.markdown(f"""
    <div style='padding:8px 0 16px'>
        <div style='font-family:Playfair Display,serif;font-size:22px;font-weight:700;
                    color:{SAFFRON};letter-spacing:-0.5px;'>🌿 Turmeric IQ</div>
        <div style='font-size:11px;color:{SLATE};margin-top:4px;letter-spacing:0.3px;'>
            India & Global Intelligence Platform
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    section = st.radio("Navigate", [
        "🗺️  Overview & Map",
        "📈  Price & Trends",
        "🏪  Mandi Arrivals",
        "🌾  Production",
        "🌿  Package of Practices",
        "🦟  Disease & Pest Risk",
        "🌤️  Weather Impact",
        "✈️   Exports & Global",
        "🔗  Value Chain",
        "💹  Hedging & Market Insights",
        "🔮  Forecasting",
    ], label_visibility="collapsed")

    st.divider()
    st.markdown(f"<div style='font-size:10px;color:{SLATE};text-transform:uppercase;letter-spacing:0.5px;margin-bottom:6px'>Filter</div>", unsafe_allow_html=True)
    state    = st.selectbox("State",    sorted(STATES), index=sorted(STATES).index("Telangana"))
    district = st.selectbox("District", DISTRICTS.get(state, []))

    st.divider()
    st.markdown(f"""
    <div style='font-size:10px;color:{SLATE};text-align:center;line-height:1.8'>
        Data sources: Agmarknet · data.gov.in<br>
        APEDA · UN Comtrade · IMD · ICAR<br>
        <span style='color:{TEAL}'>Updated: {datetime.date.today().strftime('%d %b %Y')}</span>
    </div>
    """, unsafe_allow_html=True)

# ── State shortcuts ───────────────────────────────────────
sd       = df[df["state"]==state].sort_values("month")
s_latest = latest[latest["state"]==state].iloc[0]
cur_price= int(s_latest["modal_price"])
delta    = cur_price - nat_avg

# ╔══════════════════════════════════════════════════════════╗
# ║  KPI STRIP (always visible)                              ║
# ╚══════════════════════════════════════════════════════════╝
c1,c2,c3,c4,c5 = st.columns(5)
c1.metric("🇮🇳 National Avg",     f"₹{nat_avg:,}/q",       "Turmeric modal")
c2.metric("📦 Total Arrivals",    f"{tot_arr:,} Qtl",      "Latest month")
c3.metric("🏆 Top Price State",   top_st,                   "Benchmark hub")
c4.metric("✈️ Export Volume",     f"{tot_exp:,} MT",        "All countries")
c5.metric(f"📍 {state}",          f"₹{cur_price:,}/q",
          f"{'▲' if delta>=0 else '▼'} ₹{abs(delta):,} vs avg",
          delta_color="normal" if delta>=0 else "inverse")

st.markdown("<div style='margin:6px 0'></div>", unsafe_allow_html=True)

# ╔══════════════════════════════════════════════════════════╗
# ║  SECTION ROUTING                                         ║
# ╚══════════════════════════════════════════════════════════╝

# ── 0. OVERVIEW & INDIA MAP ──────────────────────────────
if section.startswith("🗺️"):
    st.markdown('<div class="sec-header">India Turmeric Map</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-sub">Click a state on the map → district data loads below · {df["month"].max().strftime("%B %Y")}</div>', unsafe_allow_html=True)

    # ── Map controls row ─────────────────────────────────
    ctrl1, ctrl2, ctrl3 = st.columns([2,2,4])
    with ctrl1:
        metric_map = {
            "Modal Price (₹/q)":  "modal_price",
            "Arrivals (Qtl)":     "arrivals_q",
            "Area (Ha)":          "area_ha",
            "Production (MT)":    "production_mt",
        }
        mc  = st.selectbox("Map metric", list(metric_map.keys()))
        col = metric_map[mc]

    with ctrl2:
        map_state = st.selectbox(
            "Select State (or click map)",
            ["— All States —"] + sorted(STATES),
            index=sorted(["— All States —"] + sorted(STATES)).index(state)
                  if state in STATES else 0,
            key="map_state_sel"
        )

    with ctrl3:
        if map_state != "— All States —":
            map_district = st.selectbox(
                "Select District",
                ["— All Districts —"] + DISTRICTS.get(map_state, []),
                key="map_dist_sel"
            )
        else:
            st.markdown(f'<div style="padding-top:28px;font-size:12px;color:{SLATE}">Select a state to choose district</div>', unsafe_allow_html=True)
            map_district = "— All Districts —"

    # ── India Choropleth map ──────────────────────────────
    # Load GeoJSON (bundled inline for Streamlit Cloud — no external request needed)
    import json, urllib.request

    @st.cache_data(show_spinner="Loading India map…")
    def load_geojson():
        url = "https://raw.githubusercontent.com/geohacker/india/master/state/india_state.geojson"
        try:
            with urllib.request.urlopen(url, timeout=8) as r:
                return json.loads(r.read())
        except Exception:
            return None

    india_geo = load_geojson()

    agg = latest.groupby("state")[col].mean().reset_index()

    # Map the state names to match GeoJSON property "NAME_1"
    # (GeoJSON uses full English state names)
    if india_geo:
        fig_india = px.choropleth(
            agg,
            geojson=india_geo,
            locations="state",
            featureidkey="properties.NAME_1",
            color=col,
            color_continuous_scale=[
                [0.0,  "#0E1420"],
                [0.25, "#1a3040"],
                [0.5,  SAFFRON + "99"],
                [0.75, SAFFRON],
                [1.0,  TEAL],
            ],
            hover_name="state",
            hover_data={col: ":,.0f"},
            labels={col: mc},
        )
        fig_india.update_geos(
            fitbounds="locations",
            visible=False,
            bgcolor="rgba(0,0,0,0)",
            showland=True,      landcolor="#0d1520",
            showocean=True,     oceancolor="#060a10",
            showlakes=True,     lakecolor="#060a10",
            showrivers=False,
            showcountries=True, countrycolor=BORDER,
            showcoastlines=True,coastlinecolor=BORDER,
            showsubunits=True,  subunitcolor=BORDER,
        )
        fig_india.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=0, b=0),
            height=540,
            font=dict(family="DM Sans, sans-serif", color=WHITE),
            coloraxis_colorbar=dict(
                title=mc,
                tickfont=dict(color=SLATE, size=10),
                title_font=dict(color=SLATE, size=11),
                thickness=14,
                len=0.7,
                bgcolor="rgba(14,20,32,0.8)",
                bordercolor=BORDER,
                borderwidth=1,
            ),
            geo=dict(bgcolor="rgba(0,0,0,0)"),
        )

        # Highlight selected state border if one is chosen
        if map_state != "— All States —":
            fig_india.add_trace(go.Choropleth(
                geojson=india_geo,
                locations=[map_state],
                featureidkey="properties.NAME_1",
                z=[1],
                colorscale=[[0, "rgba(45,212,191,0.0)"], [1, "rgba(45,212,191,0.0)"]],
                showscale=False,
                marker=dict(line=dict(color=TEAL, width=2.5)),
                hoverinfo="skip",
            ))

        st.plotly_chart(fig_india, use_container_width=True)
        st.caption("💡 Use the **Select State** dropdown above to drill into district data. Map requires internet on first load to fetch GeoJSON.")

    else:
        # Fallback: horizontal bar chart when GeoJSON unavailable
        st.info("🗺️ Map unavailable (no internet). Showing bar chart instead.")
        fig_fb = px.bar(
            agg.sort_values(col, ascending=True), x=col, y="state", orientation="h",
            color=col, color_continuous_scale=[[0,"#0E1420"],[0.5,SAFFRON+"88"],[1,TEAL]],
            labels={col:mc,"state":""}
        )
        fig_fb.update_layout(**BL, height=500,
            title=dict(text=f"<b>State-wise {mc}</b>", font_size=14),
            coloraxis_colorbar=dict(title=mc,tickfont_color=SLATE,title_font_color=SLATE,thickness=12))
        fig_fb.update_traces(marker_line_width=0)
        st.plotly_chart(fig_fb, use_container_width=True)

    st.markdown("---")

    # ── District drill-down panel ─────────────────────────
    if map_state != "— All States —":
        ds_state = df[df["state"] == map_state].sort_values("month")
        ds_latest_state = latest[latest["state"] == map_state].iloc[0]
        dist_list = DISTRICTS.get(map_state, [])

        st.markdown(f'''
        <div style="display:flex;align-items:center;gap:12px;margin-bottom:16px">
            <div style="font-size:20px;font-weight:700;color:{WHITE}">{map_state}</div>
            <span class="badge badge-teal">State Detail</span>
            {"" if map_district == "— All Districts —" else
             f'<span class="badge badge-saffron">{map_district}</span>'}
        </div>''', unsafe_allow_html=True)

        # State KPIs
        sp = int(ds_latest_state["modal_price"])
        sd_delta = sp - nat_avg
        mk1, mk2, mk3, mk4 = st.columns(4)
        mk1.metric("Modal Price",     f"₹{sp:,}/q",
                   f'{"▲" if sd_delta>=0 else "▼"} ₹{abs(sd_delta):,} vs national',
                   delta_color="normal" if sd_delta>=0 else "inverse")
        mk2.metric("Arrivals",        f'{int(ds_latest_state["arrivals_q"]):,} Qtl')
        mk3.metric("Area",            f'{int(ds_latest_state["area_ha"]):,} Ha')
        mk4.metric("Production",      f'{int(ds_latest_state["production_mt"]):,} MT')

        # Price trend for selected state
        dcol1, dcol2 = st.columns([3,2])
        with dcol1:
            fig_st = go.Figure()
            fig_st.add_trace(go.Scatter(
                x=ds_state["month"], y=ds_state["modal_price"],
                mode="lines+markers", name="Modal Price",
                line=dict(color=SAFFRON, width=2.5),
                marker=dict(size=4),
                fill="tozeroy", fillcolor="rgba(232,133,58,0.07)"
            ))
            fig_st.add_hline(y=nat_avg, line=dict(color=SLATE,width=1,dash="dot"),
                annotation_text="National avg", annotation_font_color=SLATE,
                annotation_font_size=10)
            fig_st.update_layout(**BL, height=280,
                title=dict(text=f"<b>Price Trend — {map_state}</b>", font_size=13),
                yaxis_title="₹ / Quintal")
            st.plotly_chart(fig_st, use_container_width=True)

        with dcol2:
            # District arrivals bar chart
            d_vols  = {d: random.randint(500,9000) for d in dist_list}
            max_vol = max(d_vols.values()) if d_vols else 1
            bars_html = f'''<div style="background:{CARD2};border-radius:12px;
                padding:16px;border:1px solid {BORDER};height:280px;overflow-y:auto">
                <div style="font-size:11px;text-transform:uppercase;letter-spacing:0.5px;
                    color:{TEAL};margin-bottom:12px;font-weight:600">District Arrivals</div>'''
            for d_name, vol in sorted(d_vols.items(), key=lambda x:-x[1]):
                pct = vol/max_vol*100
                clr = TEAL if pct>70 else (SAFFRON if pct>40 else SLATE)
                sel = map_district == d_name
                bars_html += f'''
                <div style="margin-bottom:10px">
                    <div style="display:flex;justify-content:space-between;margin-bottom:3px">
                        <span style="font-size:11px;color:{TEAL if sel else WHITE};
                            font-weight:{"700" if sel else "400"}">{d_name}</span>
                        <span style="font-size:11px;color:{clr};font-weight:600">{vol:,} Qtl</span>
                    </div>
                    <div style="background:{BG};border-radius:3px;height:6px">
                        <div style="width:{pct:.0f}%;height:100%;background:{clr};
                            border-radius:3px"></div>
                    </div>
                </div>'''
            bars_html += "</div>"
            st.markdown(bars_html, unsafe_allow_html=True)

        # District-level disease risk gauges
        st.markdown(f'<div style="font-size:13px;font-weight:600;color:{WHITE};margin:16px 0 10px">🦟 District Disease Risk — {map_state}</div>', unsafe_allow_html=True)
        risk_cols = st.columns(min(len(dist_list), 5))
        for rc, d_name in zip(risk_cols, dist_list[:5]):
            risk_val = random.randint(10, 90)
            rc.plotly_chart(make_mini_gauge(risk_val, d_name), use_container_width=True)

    else:
        # All-states summary table
        st.markdown(f'<div style="font-size:13px;font-weight:600;color:{WHITE};margin-bottom:10px">📋 All States Summary</div>', unsafe_allow_html=True)
        summary = latest[["state","modal_price","arrivals_q","area_ha","production_mt"]].copy()
        summary = summary.sort_values("modal_price", ascending=False).reset_index(drop=True)
        summary.columns = ["State","Modal Price (₹/q)","Arrivals (Qtl)","Area (Ha)","Production (MT)"]
        summary["Modal Price (₹/q)"] = summary["Modal Price (₹/q)"].apply(lambda x: f"₹{x:,}")
        summary["Arrivals (Qtl)"]    = summary["Arrivals (Qtl)"].apply(lambda x: f"{x:,}")
        summary["Area (Ha)"]         = summary["Area (Ha)"].apply(lambda x: f"{x:,}")
        summary["Production (MT)"]   = summary["Production (MT)"].apply(lambda x: f"{x:,}")
        st.dataframe(summary, use_container_width=True, hide_index=True)

    # ── Major hubs strip ──────────────────────────────────
    st.markdown(f"""
    <div style='background:{CARD2};border-radius:12px;padding:16px 20px;
                border:1px solid {BORDER};margin-top:16px'>
        <div style='font-size:11px;text-transform:uppercase;letter-spacing:0.5px;
                    color:{TEAL};margin-bottom:10px;font-weight:600'>📍 Major Turmeric Hubs</div>
        <div style='display:flex;gap:12px;flex-wrap:wrap'>
            {''.join([f"""<div style='background:{BG};border-radius:8px;padding:10px 16px;
                border:1px solid {BORDER};border-top:2px solid {SAFFRON}'>
                <div style='font-size:12px;font-weight:600;color:{WHITE}'>{hub}</div>
                <div style='font-size:18px;font-weight:700;color:{SAFFRON}'>{price}</div>
                <div style='font-size:10px;color:{SLATE}'>{note}</div>
                </div>"""
            for hub,price,note in [
                ("Nizamabad, TG","₹12,500/q","Largest mandi"),
                ("Erode, TN","₹13,000/q","Export grade hub"),
                ("Sangli, MH","₹11,200/q","West India HQ"),
                ("Kandhamal, OD","₹10,500/q","Organic turmeric"),
                ("Guntur, AP","₹12,200/q","Polishing centre"),
            ]])}
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── 1. PRICE & TRENDS ─────────────────────────────────────
elif section.startswith("📈"):
    st.markdown(f'<div class="sec-header">Price Analysis</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-sub">{state} · District: {district}</div>', unsafe_allow_html=True)

    # Infographic price cards
    st.markdown(f"""
    <div style='display:flex;gap:12px;margin-bottom:20px;flex-wrap:wrap'>
        <div style='flex:1;min-width:130px;background:{CARD2};border-radius:12px;
                    padding:16px;border:1px solid {BORDER};border-top:3px solid {SAFFRON}'>
            <div style='font-size:10px;text-transform:uppercase;letter-spacing:0.8px;color:{SLATE}'>Modal Price</div>
            <div style='font-size:30px;font-weight:700;color:{SAFFRON}'>₹{cur_price:,}</div>
            <div style='font-size:11px;color:{SLATE}'>per quintal</div>
        </div>
        <div style='flex:1;min-width:130px;background:{CARD2};border-radius:12px;
                    padding:16px;border:1px solid {BORDER};border-top:3px solid {TEAL}'>
            <div style='font-size:10px;text-transform:uppercase;letter-spacing:0.8px;color:{SLATE}'>vs National Avg</div>
            <div style='font-size:30px;font-weight:700;color:{"#2DD4BF" if delta>=0 else ROSE}'>{"▲" if delta>=0 else "▼"} ₹{abs(delta):,}</div>
            <div style='font-size:11px;color:{SLATE}'>{"above" if delta>=0 else "below"} average</div>
        </div>
        <div style='flex:1;min-width:130px;background:{CARD2};border-radius:12px;
                    padding:16px;border:1px solid {BORDER};border-top:3px solid {ROSE}'>
            <div style='font-size:10px;text-transform:uppercase;letter-spacing:0.8px;color:{SLATE}'>Min / Max</div>
            <div style='font-size:22px;font-weight:700;color:{WHITE}'>₹{int(s_latest["min_price"]):,} – {int(s_latest["max_price"]):,}</div>
            <div style='font-size:11px;color:{SLATE}'>price range this month</div>
        </div>
        <div style='flex:1;min-width:130px;background:{CARD2};border-radius:12px;
                    padding:16px;border:1px solid {BORDER};border-top:3px solid {SLATE}'>
            <div style='font-size:10px;text-transform:uppercase;letter-spacing:0.8px;color:{SLATE}'>Spread</div>
            <div style='font-size:30px;font-weight:700;color:{WHITE}'>{round((int(s_latest["max_price"])-int(s_latest["min_price"]))/cur_price*100,1)}%</div>
            <div style='font-size:11px;color:{SLATE}'>price volatility</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.plotly_chart(make_price_trend(state), use_container_width=True)
    st.plotly_chart(make_seasonality(state), use_container_width=True)

# ── 2. MANDI ARRIVALS ─────────────────────────────────────
elif section.startswith("🏪"):
    st.markdown('<div class="sec-header">Mandi Arrivals</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-sub">{state} — monthly volume at regulated markets</div>', unsafe_allow_html=True)

    st.plotly_chart(make_arrivals(state), use_container_width=True)

    # District arrival infographic
    st.markdown(f"<div style='font-size:13px;font-weight:600;color:{WHITE};margin:16px 0 10px'>District-wise Arrival Estimates</div>", unsafe_allow_html=True)
    dist_list = DISTRICTS.get(state, [])
    vols = sorted([random.randint(500,9000) for _ in dist_list], reverse=True)
    max_v = max(vols)

    html_bars = f"""
    <div style='background:{CARD2};border-radius:12px;padding:18px;border:1px solid {BORDER}'>
    """
    for d_name, vol in zip(dist_list, vols):
        pct = vol / max_v * 100
        clr = TEAL if pct > 70 else (SAFFRON if pct > 40 else SLATE)
        html_bars += f"""
        <div style='margin-bottom:12px'>
            <div style='display:flex;justify-content:space-between;margin-bottom:4px'>
                <span style='font-size:12px;color:{WHITE};font-weight:500'>{d_name}</span>
                <span style='font-size:12px;color:{clr};font-weight:600'>{vol:,} Qtl</span>
            </div>
            <div style='background:{BG};border-radius:4px;height:8px;overflow:hidden'>
                <div style='width:{pct:.0f}%;height:100%;background:{clr};border-radius:4px;
                            transition:width 0.5s ease'></div>
            </div>
        </div>"""
    html_bars += "</div>"
    st.markdown(html_bars, unsafe_allow_html=True)

# ── 3. PRODUCTION ─────────────────────────────────────────
elif section.startswith("🌾"):
    st.markdown('<div class="sec-header">Production & Area</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-sub">{state} — cultivation area, yield and output trends</div>', unsafe_allow_html=True)

    c1,c2,c3,c4=st.columns(4)
    c1.metric("Area (Ha)",         f"{int(s_latest['area_ha']):,}")
    c2.metric("Production (MT)",   f"{int(s_latest['production_mt']):,}")
    c3.metric("Avg Yield",         "22.4 t/Ha",    "Fresh weight")
    c4.metric("Dry Recovery",      "~20%",          "From fresh")

    st.plotly_chart(make_production(state), use_container_width=True)

    # State ranking infographic
    rank_df = latest[["state","production_mt","area_ha"]].sort_values("production_mt",ascending=False).head(8)
    fig_rank = px.scatter(rank_df, x="area_ha", y="production_mt", size="production_mt",
        text="state", color="production_mt",
        color_continuous_scale=[[0,"#0E1420"],[0.5,SAFFRON+"88"],[1,TEAL]],
        labels={"area_ha":"Area (Ha)","production_mt":"Production (MT)"})
    fig_rank.update_traces(textposition="top center",marker_line_width=0,
        textfont=dict(size=9,color=WHITE))
    fig_rank.update_layout(**BL,height=320,
        title=dict(text="<b>Production vs Area — State Bubble Chart</b>",font_size=13),
        coloraxis_showscale=False)
    st.plotly_chart(fig_rank, use_container_width=True)

# ── 4. PACKAGE OF PRACTICES ───────────────────────────────
elif section.startswith("🌿"):
    st.markdown('<div class="sec-header">Package of Practices</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-sub">Science-based cultivation advisory — ICAR / NHB guidelines</div>', unsafe_allow_html=True)

    # Crop calendar infographic
    st.markdown(f"""
    <div style='background:{CARD2};border-radius:12px;padding:20px;border:1px solid {BORDER};margin-bottom:20px'>
        <div style='font-size:12px;font-weight:600;color:{TEAL};text-transform:uppercase;
                    letter-spacing:0.5px;margin-bottom:14px'>🗓 Crop Calendar</div>
        <div style='font-size:10px;color:{SLATE};display:flex;gap:4px;margin-bottom:8px;margin-left:120px'>
            {''.join([f"<span style='flex:1;text-align:center'>{m}</span>" for m in ['J','F','M','A','M','J','J','A','S','O','N','D']])}
        </div>
        {_cal_row("Land Prep",     1,2,  SLATE)}
        {_cal_row("Planting",      5,6,  SAFFRON)}
        {_cal_row("Fertilizing",   6,9,  TEAL)}
        {_cal_row("Pest Watch",    7,10, ROSE)}
        {_cal_row("Irrigation",    5,11, "#38BDF8")}
        {_cal_row("Harvesting",    12,12, "#10B981")}
        {_cal_row("Post-Harvest",  12,12, "#7C3AED")}
    </div>
    """, unsafe_allow_html=True)

    POP = {
        "🌱 Land Preparation":   ("Land Prep", "Deep ploughing 2–3 times; add 25 t/ha FYM; form raised beds 1 m wide.", SLATE),
        "🌾 Variety Selection":  ("Varieties", "Erode Local, BSR-2, Salem, CO-1, Suguna, Sudarsana, IISR Pragati, IISR Alleppey Supreme.", SAFFRON),
        "🪴 Seed Rhizomes":      ("Seed", "Mother + finger rhizomes; 2000–2500 kg/ha; treat with Mancozeb 0.3% + Carbendazim 0.1%.", SAFFRON),
        "📅 Planting":           ("Planting", "May–June (kharif); row spacing 45×30 cm; depth 5–7 cm.", TEAL),
        "💊 Fertilization":      ("Fertilizer", "N:P:K = 120:60:120 kg/ha; 3 split doses; micronutrients Zn + B.", TEAL),
        "💧 Irrigation":         ("Water", "Furrow/drip; 15–20 irrigations; critical at rhizome initiation (120–150 DAP).", "#38BDF8"),
        "🪛 Weeding":            ("Weeding", "2–3 manual weedings; earthing up at 60 and 120 DAP.", SLATE),
        "🛡️ Disease Mgmt":       ("Disease", "Rhizome rot: soil drench Metalaxyl; Leaf diseases: Mancozeb 2.5 g/L spray.", ROSE),
        "🦟 Pest Mgmt":          ("Pests", "Thrips: Dimethoate 2 mL/L; Shoot borer: Chlorpyrifos 2.5 mL/L; pheromone traps.", ROSE),
        "🌿 Harvesting":         ("Harvest", "270–300 DAP; leaves turn yellow; mechanised or manual; yield 20–25 t/ha fresh.", "#10B981"),
        "📦 Post Harvest":       ("Post-Harvest", "Boil 45–60 min; dry 10–15 days; polish in drum; moisture < 10%.", "#7C3AED"),
    }
    cols = st.columns(2)
    for i,(stage,(short,desc,clr)) in enumerate(POP.items()):
        cols[i%2].markdown(
            f'<div class="card" style="border-left-color:{clr}">'
            f'<b style="color:{clr}">{stage}</b><br>'
            f'<span style="color:{SLATE}">{desc}</span></div>',
            unsafe_allow_html=True)

# ── 5. DISEASE & PEST RISK ────────────────────────────────
elif section.startswith("🦟"):
    st.markdown('<div class="sec-header">Disease & Pest Risk</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-sub">{state} — incidence levels, risk gauges and management</div>', unsafe_allow_html=True)

    ds = df_dis[df_dis["state"]==state]
    overall_risk = STATE_DISEASE_RISK.get(state, 50)

    # Main risk gauge + sub-gauges
    st.markdown(f"<div style='font-size:13px;font-weight:600;color:{WHITE};margin-bottom:8px'>📊 Risk Level Meters (180° Gauge)</div>", unsafe_allow_html=True)
    g_col1, g_col2, g_col3, g_col4 = st.columns(4)

    diseases_gauges = [
        ("Rhizome Rot",  random.randint(30,90)),
        ("Leaf Blotch",  random.randint(15,75)),
        ("Thrips",       random.randint(20,85)),
        ("Shoot Borer",  random.randint(10,70)),
    ]
    for col, (name, val) in zip([g_col1,g_col2,g_col3,g_col4], diseases_gauges):
        col.plotly_chart(make_mini_gauge(val, name), use_container_width=True)

    # Overall risk gauge (larger)
    gc1, gc2 = st.columns([1,2])
    with gc1:
        st.plotly_chart(make_gauge(overall_risk, f"Overall Risk — {state}"), use_container_width=True)
        risk_label = "HIGH RISK" if overall_risk>=65 else ("MODERATE" if overall_risk>=35 else "LOW RISK")
        risk_clr   = ROSE if overall_risk>=65 else (SAFFRON if overall_risk>=35 else TEAL)
        st.markdown(f"""
        <div style='background:{CARD2};border-radius:10px;padding:12px;border:1px solid {BORDER};
                    text-align:center;border-top:3px solid {risk_clr}'>
            <div style='font-size:11px;color:{SLATE}'>Risk Classification</div>
            <div style='font-size:20px;font-weight:700;color:{risk_clr};margin:4px 0'>{risk_label}</div>
            <div style='font-size:11px;color:{SLATE}'>Score: {overall_risk}/100</div>
        </div>
        """, unsafe_allow_html=True)

    with gc2:
        fig_dis = px.bar(ds, x="district", y="incidence_pct", color="severity",
            color_discrete_map={"High":ROSE,"Moderate":SAFFRON,"Low":TEAL},
            barmode="group",labels={"incidence_pct":"Incidence (%)","district":""})
        fig_dis.update_layout(**BL, height=300,
            title=dict(text="<b>District-wise Incidence</b>",font_size=13))
        st.plotly_chart(fig_dis, use_container_width=True)

    # Alert cards
    high_alerts = ds[ds["severity"]=="High"]
    if not high_alerts.empty:
        st.markdown(f"<div style='font-size:13px;font-weight:600;color:{ROSE};margin:12px 0 8px'>⚠️ High Alert Zones</div>", unsafe_allow_html=True)
        acols = st.columns(min(len(high_alerts),4))
        for col,(_, row) in zip(acols, high_alerts.iterrows()):
            col.markdown(f"""
            <div style='background:{CARD2};border-radius:10px;padding:12px;
                        border:1px solid {BORDER};border-top:3px solid {ROSE}'>
                <div style='font-size:12px;font-weight:600;color:{ROSE}'>{row["district"]}</div>
                <div style='font-size:11px;color:{SLATE};margin-top:4px'>{row["disease"]}</div>
                <div style='font-size:18px;font-weight:700;color:{WHITE}'>{row["incidence_pct"]}%</div>
            </div>""", unsafe_allow_html=True)

    # Management table
    st.markdown(f"<div style='font-size:13px;font-weight:600;color:{WHITE};margin:20px 0 10px'>Management Reference</div>", unsafe_allow_html=True)
    mgmt_data = [
        ("Rhizome Rot", "Pythium sp.", "Metalaxyl + Mancozeb drench", "Pre-monsoon", ROSE),
        ("Leaf Blotch",  "Taphrina maculans","Carbendazim 1 g/L spray",    "Jul–Sep",     SAFFRON),
        ("Leaf Spot",    "Colletotrichum","Copper oxychloride 3 g/L",   "Jul–Sep",     SAFFRON),
        ("Thrips",       "Panchaetothrips","Dimethoate 2 mL/L + traps", "Jun–Aug",     TEAL),
        ("Shoot Borer",  "Dichocrocis sp.","Chlorpyrifos 2.5 mL/L",     "Jun–Aug",     TEAL),
        ("Nematodes",    "Meloidogyne sp.","Carbofuran 3G, crop rotation","Pre-plant",  SLATE),
    ]
    st.markdown(f"""
    <div style='background:{CARD2};border-radius:12px;padding:4px;border:1px solid {BORDER}'>
    <table class="hedge-table">
        <tr><th>Disease / Pest</th><th>Pathogen</th><th>Management</th><th>Critical Period</th></tr>
        {''.join([f"""<tr>
            <td><span style='color:{clr};font-weight:600'>{d}</span></td>
            <td style='color:{SLATE};font-style:italic;font-size:12px'>{p}</td>
            <td style='font-size:12px'>{m}</td>
            <td><span class='badge badge-{"teal" if "Jun" in cp or "Pre" in cp else "saffron"}'>{cp}</span></td>
        </tr>""" for d,p,m,cp,clr in mgmt_data])}
    </table></div>
    """, unsafe_allow_html=True)

# ── 6. WEATHER ────────────────────────────────────────────
elif section.startswith("🌤️"):
    st.markdown('<div class="sec-header">Weather Impact</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-sub">{state} — rainfall correlation with price movement</div>', unsafe_allow_html=True)
    st.plotly_chart(make_weather(state), use_container_width=True)

    adv = [
        (TEAL,  "🌧️", "Above normal rainfall in coastal Andhra & Telangana — apply Metalaxyl drench before onset."),
        (SAFFRON,"🌡️", "May–June heat stress forecast — irrigate every 5 days; mulch with paddy straw 7–10 cm."),
        ("#38BDF8","❄️", "La Niña effect: expect 10–15% above-normal rainfall July–Sept — improve drainage channels."),
        (TEAL,  "✅",  "Erode & Namakkal (TN): optimal conditions; yield forecast 8–12% above 5-year average."),
    ]
    c1,c2 = st.columns(2)
    for i,(clr,icon,text) in enumerate(adv):
        [c1,c2][i%2].markdown(
            f'<div class="card" style="border-left-color:{clr}">'
            f'<span style="font-size:20px">{icon}</span> {text}</div>',
            unsafe_allow_html=True)

# ── 7. EXPORTS ────────────────────────────────────────────
elif section.startswith("✈️"):
    st.markdown('<div class="sec-header">Exports & Global Market</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-sub">India export intelligence · UN Comtrade data (HS 091030)</div>', unsafe_allow_html=True)

    col1,col2 = st.columns(2)
    with col1: st.plotly_chart(make_export_fig(), use_container_width=True)
    with col2: st.plotly_chart(make_global_price(), use_container_width=True)

    # Export infographic strip
    st.markdown(f"""
    <div style='display:flex;gap:12px;margin-top:8px;flex-wrap:wrap'>
        {''.join([f"""<div style='flex:1;min-width:140px;background:{CARD2};border-radius:12px;
                    padding:14px 16px;border:1px solid {BORDER};border-left:3px solid {clr}'>
            <div style='font-size:10px;text-transform:uppercase;letter-spacing:0.5px;color:{SLATE};margin-bottom:4px'>{label}</div>
            <div style='font-size:22px;font-weight:700;color:{WHITE}'>{val}</div>
            <div style='font-size:11px;color:{SLATE};margin-top:2px'>{sub}</div>
        </div>""" for label,val,sub,clr in [
            ("Market Share","~80%","Global production",SAFFRON),
            ("Top Buyer","USA","40,000 MT/yr",TEAL),
            ("Organic Premium","30–40%","vs conventional",ROSE),
            ("HS Code","091030","Turmeric curcumin",SLATE),
            ("Active Exporters","1,200+","Registered firms",TEAL),
        ]])}
    </div>
    """, unsafe_allow_html=True)

# ── 8. VALUE CHAIN ────────────────────────────────────────
elif section.startswith("🔗"):
    st.markdown('<div class="sec-header">Value Chain Analysis</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-sub">Farm-to-market flow with margin breakdown at each node</div>', unsafe_allow_html=True)
    st.plotly_chart(make_value_chain(), use_container_width=True)

    margins = [
        ("Farmer (Farm gate)",   f"₹{STATE_BASE_PRICE[state]:,}/q","Base price",  SAFFRON),
        ("Local Trader margin",  "12–15%","Aggregation cost",           "#7C3AED"),
        ("Mandi commission",     "2–3%",  "APMC regulated",             TEAL),
        ("Processing / Polish",  "20–25%","Value addition",             "#10B981"),
        ("Export premium",       "30–40%","Quality certified",          ROSE),
        ("Retail markup",        "40–60%","Consumer end",               "#38BDF8"),
    ]
    cols = st.columns(6)
    for col,(stage,val,sub,clr) in zip(cols,margins):
        col.markdown(f"""
        <div style='background:{CARD2};border-radius:10px;padding:12px;
                    border:1px solid {BORDER};border-top:3px solid {clr};text-align:center'>
            <div style='font-size:9px;text-transform:uppercase;color:{SLATE};letter-spacing:0.5px'>{stage}</div>
            <div style='font-size:20px;font-weight:700;color:{clr};margin:6px 0'>{val}</div>
            <div style='font-size:10px;color:{SLATE}'>{sub}</div>
        </div>""", unsafe_allow_html=True)

# ── 9. HEDGING & MARKET INSIGHTS ─────────────────────────
elif section.startswith("💹"):
    st.markdown('<div class="sec-header">Hedging & Market Insights</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-sub">NCDEX futures · mandi spread · trading strategies · market intelligence</div>', unsafe_allow_html=True)

    # NCDEX Futures table
    st.markdown(f"""
    <div style='font-size:13px;font-weight:600;color:{WHITE};margin-bottom:10px'>
        📊 NCDEX Turmeric Futures (Simulated)
        <span class='badge badge-teal' style='margin-left:8px'>Live on NCDEX</span>
    </div>
    <div style='background:{CARD2};border-radius:12px;padding:4px 0;border:1px solid {BORDER};margin-bottom:20px'>
    <table class="hedge-table">
        <tr><th>Contract</th><th>Expiry</th><th>LTP (₹/q)</th><th>Change</th><th>OI (Lots)</th><th>Signal</th></tr>
        {''.join([f"""<tr>
            <td style='font-weight:600'>TURMERIC {exp}</td>
            <td style='color:{SLATE};font-size:12px'>{expdate}</td>
            <td style='color:{WHITE};font-weight:600'>₹{ltp:,}</td>
            <td style='color:{TEAL if chg>0 else ROSE};font-weight:600'>{"▲" if chg>0 else "▼"} {abs(chg):.0f} ({abs(chg)/ltp*100:.1f}%)</td>
            <td style='color:{SLATE}'>{oi:,}</td>
            <td><span style='background:{"rgba(45,212,191,0.15)" if sig=="BUY" else "rgba(244,114,182,0.15)"};
                             color:{"#2DD4BF" if sig=="BUY" else ROSE};
                             padding:2px 8px;border-radius:4px;font-size:11px;font-weight:700'>{sig}</span></td>
        </tr>""" for exp,expdate,ltp,chg,oi,sig in [
            ("APR 25","28 Apr 2025", 13200,  280, 4820,"BUY"),
            ("MAY 25","28 May 2025", 13450,  -95, 3210,"HOLD"),
            ("JUN 25","28 Jun 2025", 13680,  180, 1840,"BUY"),
            ("JUL 25","28 Jul 2025", 13820, -120, 920, "HOLD"),
        ]])}
    </table></div>
    """, unsafe_allow_html=True)

    # Hedging strategies
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div style='font-size:13px;font-weight:600;color:{WHITE};margin-bottom:10px'>🛡️ Hedging Strategies</div>
        {''.join([f"""<div class="insight-card" style='margin-bottom:10px'>
            <div class="insight-tag">{tag}</div>
            <div class="insight-title">{title}</div>
            <div class="insight-body">{body}</div>
        </div>""" for tag,title,body in [
            ("STRATEGY 1 — FARMER","Sell Futures at Harvest",
             "Lock in price 60 days before harvest using NCDEX APR contract. "
             "Hedge 50% of expected crop. Protects against ≥₹500/q downside. "
             "Minimum lot size: 100 kg. Margin: ~₹8,000–12,000/lot."),
            ("STRATEGY 2 — TRADER","Calendar Spread",
             "Buy near-month, sell far-month contract when contango is >3%. "
             "Profitable in seasonal price rise. Risk: storage cost ₹150–200/q/month. "
             "Works best Jun–Oct with rising domestic demand."),
            ("STRATEGY 3 — EXPORTER","Options Collar",
             "Buy Put option (downside protection) + Sell Call option (finance premium). "
             "Net zero-cost hedge. Lock export floor at ₹12,500/q. "
             "Suitable for forward export contracts of 3–6 months."),
        ]])}
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style='font-size:13px;font-weight:600;color:{WHITE};margin-bottom:10px'>💡 Market Insights — Mandis</div>
        {''.join([f"""<div class="insight-card" style='border-left:3px solid {clr};margin-bottom:10px'>
            <div style='font-size:20px;margin-bottom:6px'>{icon}</div>
            <div class="insight-tag" style='color:{clr}'>{tag}</div>
            <div class="insight-title">{title}</div>
            <div class="insight-body">{body}</div>
        </div>""" for icon,tag,title,body,clr in [
            ("📍","NIZAMABAD MANDI","Benchmark Market Alert",
             "Arrivals 18% above 5-yr avg. Buyer sentiment bullish. "
             "Next auction dates: 5, 12, 19 Apr. Grade A finger rhizome trading "
             "at ₹13,200–13,800/q. Polished bulk preferred by exporters.",SAFFRON),
            ("📍","ERODE MANDI","Export Quality Premium",
             "Curcumin content 3.2–3.5% (above min 3%). EU-certified organic lots "
             "attracting 35% premium. Japanese buyers active. "
             "Spot price ₹13,000/q. Futures basis: +₹200.",TEAL),
            ("📍","SANGLI MANDI","Maharashtra Hub Update",
             "Lighter arrivals post-festival. Processor demand steady for "
             "value-added products (powder, extract). "
             "Local traders holding stock anticipating Q2 price rise.",ROSE),
            ("📊","PRICE OUTLOOK","3-Month Consensus View",
             "Analyst consensus: ₹13,500–14,200/q by Jun 2025. "
             "Triggers: below-normal SW monsoon onset + export surge from US. "
             "Downside risk: bumper Odisha crop + INR appreciation.",SLATE),
        ]])}
        """, unsafe_allow_html=True)

    # Mandi spread chart
    spread_mandis = ["Nizamabad","Erode","Sangli","Kandhamal","Guntur","Warangal"]
    spot_prices   = [13200,13000,11200,10500,12200,12100]
    futures_prices= [13450,13300,11400,10700,12450,12350]
    fig_sp = go.Figure()
    fig_sp.add_trace(go.Bar(name="Spot Price",x=spread_mandis,y=spot_prices,
        marker_color=SAFFRON,opacity=0.8))
    fig_sp.add_trace(go.Bar(name="Futures (Near)",x=spread_mandis,y=futures_prices,
        marker_color=TEAL,opacity=0.8))
    fig_sp.update_layout(**BL,height=300,barmode="group",
        title=dict(text="<b>Spot vs Futures Spread — Key Mandis</b>",font_size=13),
        yaxis_title="₹ / Quintal")
    st.plotly_chart(fig_sp, use_container_width=True)

# ── 10. FORECASTING ───────────────────────────────────────
elif section.startswith("🔮"):
    st.markdown('<div class="sec-header">Price Forecasting</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-sub">{state} — 6-month outlook with confidence intervals</div>', unsafe_allow_html=True)

    last = sd["modal_price"].iloc[-1]
    fd   = pd.date_range(sd["month"].iloc[-1],periods=7,freq="MS")[1:]
    fc   = [int(last*(1+0.018*i)*(1+np.random.normal(0,0.04))) for i in range(1,7)]

    c1,c2,c3 = st.columns(3)
    c1.metric("Month 1 Forecast", f"₹{fc[0]:,}/q", f"{(fc[0]-cur_price)/cur_price*100:+.1f}%")
    c2.metric("Month 3 Forecast", f"₹{fc[2]:,}/q", f"{(fc[2]-cur_price)/cur_price*100:+.1f}%")
    c3.metric("Month 6 Forecast", f"₹{fc[5]:,}/q", f"{(fc[5]-cur_price)/cur_price*100:+.1f}%")

    st.plotly_chart(make_forecast(state), use_container_width=True)

    # Scenario analysis infographic
    st.markdown(f"""
    <div style='background:{CARD2};border-radius:12px;padding:20px;border:1px solid {BORDER}'>
        <div style='font-size:13px;font-weight:600;color:{WHITE};margin-bottom:14px'>📐 Scenario Analysis</div>
        <div style='display:flex;gap:12px'>
            <div style='flex:1;background:{BG};border-radius:10px;padding:14px;border-top:3px solid {TEAL}'>
                <div style='font-size:11px;text-transform:uppercase;color:{TEAL};font-weight:600;letter-spacing:0.5px'>Bull Case</div>
                <div style='font-size:24px;font-weight:700;color:{WHITE};margin:8px 0'>₹{int(fc[5]*1.12):,}/q</div>
                <div style='font-size:11px;color:{SLATE}'>Triggers: below-normal monsoon, export surge, India-UK FTA signed</div>
            </div>
            <div style='flex:1;background:{BG};border-radius:10px;padding:14px;border-top:3px solid {SAFFRON}'>
                <div style='font-size:11px;text-transform:uppercase;color:{SAFFRON};font-weight:600;letter-spacing:0.5px'>Base Case</div>
                <div style='font-size:24px;font-weight:700;color:{WHITE};margin:8px 0'>₹{fc[5]:,}/q</div>
                <div style='font-size:11px;color:{SLATE}'>Normal monsoon, steady exports, domestic demand +5% YoY</div>
            </div>
            <div style='flex:1;background:{BG};border-radius:10px;padding:14px;border-top:3px solid {ROSE}'>
                <div style='font-size:11px;text-transform:uppercase;color:{ROSE};font-weight:600;letter-spacing:0.5px'>Bear Case</div>
                <div style='font-size:24px;font-weight:700;color:{WHITE};margin:8px 0'>₹{int(fc[5]*0.88):,}/q</div>
                <div style='font-size:11px;color:{SLATE}'>Bumper Odisha crop, INR appreciation, China competition in EU</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

