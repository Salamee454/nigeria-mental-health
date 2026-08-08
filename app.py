import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

# ── Page config ───────────────────────────────────────────────────
st.set_page_config(
    page_title="Nigeria Mental Health Crisis Dashboard",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { background-color: #0e1117; }
    .metric-card {
        background: linear-gradient(135deg, #1e2130, #252a3d);
        border: 1px solid #3d4566;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        margin: 8px 0;
    }
    .metric-number {
        font-size: 2.4rem;
        font-weight: 800;
        color: #4fc3f7;
        margin: 0;
    }
    .metric-label {
        font-size: 0.85rem;
        color: #9aa3b8;
        margin: 4px 0 0 0;
    }
    .metric-source {
        font-size: 0.70rem;
        color: #5a6380;
        margin: 6px 0 0 0;
        font-style: italic;
    }
    .section-header {
        background: linear-gradient(90deg, #1a237e, #283593);
        padding: 14px 20px;
        border-radius: 10px;
        margin: 20px 0 15px 0;
        border-left: 4px solid #4fc3f7;
    }
    .insight-box {
        background: #1a2332;
        border: 1px solid #2d4a6e;
        border-left: 4px solid #29b6f6;
        border-radius: 8px;
        padding: 14px 18px;
        margin: 10px 0;
        font-size: 0.92rem;
        color: #cfd8dc;
    }
    .warning-box {
        background: #2d1b1b;
        border: 1px solid #5c2a2a;
        border-left: 4px solid #ef5350;
        border-radius: 8px;
        padding: 14px 18px;
        margin: 10px 0;
        font-size: 0.92rem;
        color: #ffcdd2;
    }
    .source-tag {
        font-size: 0.72rem;
        color: #607d8b;
        font-style: italic;
    }
    h1 { color: #e3f2fd !important; }
    h2 { color: #bbdefb !important; }
    h3 { color: #90caf9 !important; }
    .stMetric { background: #1e2130; border-radius: 10px; padding: 10px; }
</style>
""", unsafe_allow_html=True)

# ── Load datasets ─────────────────────────────────────────────────
@st.cache_data
def load_data():
    base = os.path.dirname(os.path.abspath(__file__)) + "/data/"
    return {
        "prevalence":  pd.read_csv(base + "01_prevalence_burden.csv"),
        "workforce":   pd.read_csv(base + "02_workforce_infrastructure.csv"),
        "gender":      pd.read_csv(base + "03_gender_split.csv"),
        "stigma":      pd.read_csv(base + "04_stigma.csv"),
        "budget":      pd.read_csv(base + "05_budget_policy.csv"),
        "regional":    pd.read_csv(base + "06_regional_comparison.csv"),
        "conditions":  pd.read_csv(base + "07_conditions_breakdown.csv"),
    }

data = load_data()

# ── Colour palette ────────────────────────────────────────────────
BLUE    = "#4fc3f7"
RED     = "#ef5350"
GREEN   = "#66bb6a"
AMBER   = "#ffa726"
PURPLE  = "#ab47bc"
TEAL    = "#26c6da"
COLORS  = [BLUE, RED, GREEN, AMBER, PURPLE, TEAL,
           "#ec407a", "#8d6e63", "#78909c"]
TEMPLATE = "plotly_dark"

# ══════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/7/79/Flag_of_Nigeria.svg/320px-Flag_of_Nigeria.svg.png", width=80)
    st.markdown("## 🧠 Nigeria Mental Health")
    st.markdown("### Crisis Dashboard")
    st.markdown("---")
    section = st.radio(
        "Navigate to Section",
        ["🏠 Overview & Key Facts",
         "📈 Prevalence & Burden",
         "👨‍⚕️ Workforce & Infrastructure",
         "⚧ Gender Analysis",
         "😔 Stigma & Help-Seeking",
         "💰 Budget & Policy Timeline",
         "🌍 Regional Comparison",
         "🩺 Conditions Breakdown"],
        index=0
    )
    st.markdown("---")
    st.markdown("**Data Sources**")
    st.markdown("""
    - WHO-AIMS Nigeria Report
    - TC Health Nigeria, 2024
    - ScienceDirect, 2021
    - Nigerian Health Journal, 2026
    - The Lancet / Lancet Psychiatry, 2023
    - PMC Systematic Review Africa, 2023
    - WHO Mental Health Atlas, 2024
    - Al Jazeera / Africa Check, 2019
    - Lagos State Mental Health Survey, 2018
    """)
    st.markdown("---")
    st.markdown("<span class='source-tag'>Dashboard by Abdulsalam Abdullateef<br>Data Analysis Portfolio Project<br>June 2026</span>", unsafe_allow_html=True)

# # ══════════════════════════════════════════════════════════════════
# # SECTION 1 — OVERVIEW
# # ══════════════════════════════════════════════════════════════════
# if section == "🏠 Overview & Key Facts":
#     st.markdown("# 🧠 Nigeria Mental Health Crisis Dashboard")
#     st.markdown("### A data-driven analysis of Nigeria's mental health landscape — prevalence, workforce gaps, stigma, gender disparities, and policy progress")
#     st.markdown("---")

#     st.markdown("<div class='warning-box'>⚠️ <strong>The Scale of the Crisis:</strong> An estimated 40 million Nigerians live with a mental health condition — yet 90% receive no treatment. Nigeria has only 130 psychiatrists for a population of 225 million people. This dashboard visualises the full scope of the crisis using peer-reviewed data.</div>", unsafe_allow_html=True)

#     st.markdown("### 📊 Key Statistics at a Glance")
#     col1, col2, col3, col4 = st.columns(4)

#     with col1:
#         st.markdown("""<div class='metric-card'>
#         <p class='metric-number'>40M</p>
#         <p class='metric-label'>Nigerians with mental health conditions</p>
#         <p class='metric-source'>TC Health, 2024</p>
#         </div>""", unsafe_allow_html=True)

#     with col2:
#         st.markdown("""<div class='metric-card'>
#         <p class='metric-number'>90%</p>
#         <p class='metric-label'>Treatment gap — receive no care</p>
#         <p class='metric-source'>WHO-AIMS Nigeria</p>
#         </div>""", unsafe_allow_html=True)

#     with col3:
#         st.markdown("""<div class='metric-card'>
#         <p class='metric-number'>130</p>
#         <p class='metric-label'>Psychiatrists for 225M people</p>
#         <p class='metric-source'>WHO-AIMS Nigeria</p>
#         </div>""", unsafe_allow_html=True)

#     with col4:
#         st.markdown("""<div class='metric-card'>
#         <p class='metric-number'>0.06</p>
#         <p class='metric-label'>Psychiatrists per 100,000 people</p>
#         <p class='metric-source'>WHO recommends: 1.0</p>
#         </div>""", unsafe_allow_html=True)

#     st.markdown("---")
#     col5, col6, col7, col8 = st.columns(4)

#     with col5:
#         st.markdown("""<div class='metric-card'>
#         <p class='metric-number'>₦0.30%</p>
#         <p class='metric-label'>Of health budget goes to mental health</p>
#         <p class='metric-source'>Nigerian Health Journal, 2026</p>
#         </div>""", unsafe_allow_html=True)

#     with col6:
#         st.markdown("""<div class='metric-card'>
#         <p class='metric-number'>71%</p>
#         <p class='metric-label'>Of Nigerians experience perceived stigma</p>
#         <p class='metric-source'>PMC Africa Review, 2023</p>
#         </div>""", unsafe_allow_html=True)

#     with col7:
#         st.markdown("""<div class='metric-card'>
#         <p class='metric-number'>2021</p>
#         <p class='metric-label'>Year Nigeria passed its first Mental Health Act</p>
#         <p class='metric-source'>The Lancet, 2023</p>
#         </div>""", unsafe_allow_html=True)

#     with col8:
#         st.markdown("""<div class='metric-card'>
#         <p class='metric-number'>8</p>
#         <p class='metric-label'>Psychiatric hospitals in the entire country</p>
#         <p class='metric-source'>WHO-AIMS Nigeria</p>
#         </div>""", unsafe_allow_html=True)

#     st.markdown("---")
#     st.markdown("### 🗺️ Navigate the Dashboard")
#     st.info("Use the sidebar to explore each section: Prevalence trends, Workforce gaps, Gender analysis, Stigma data, Budget history, Regional comparisons, and Conditions breakdown.")
# ══════════════════════════════════════════════════════════════════
# SECTION 1 — OVERVIEW (dense grid layout, like a BI dashboard)
# ══════════════════════════════════════════════════════════════════
if section == "🏠 Overview & Key Facts":
    st.markdown("# 🧠 Nigeria Mental Health Crisis Dashboard")
    st.markdown("### A data-driven analysis of Nigeria's mental health landscape")
    st.markdown("---")

    # ── KPI row ───────────────────────────────────────────────────
    col1, col2, col3, col4 = st.columns(4)
    kpis = [
        ("40M", "Nigerians with a mental health condition", "TC Health, 2024"),
        ("90%", "Treatment gap — receive no care", "WHO-AIMS Nigeria"),
        ("130", "Psychiatrists for 225M people", "WHO-AIMS Nigeria"),
        ("0.30%", "Of health budget goes to mental health", "Nigerian Health Journal, 2026"),
    ]
    for col, (num, label, src) in zip([col1, col2, col3, col4], kpis):
        with col:
            st.markdown(f"""<div class='metric-card'>
            <p class='metric-number'>{num}</p>
            <p class='metric-label'>{label}</p>
            <p class='metric-source'>{src}</p>
            </div>""", unsafe_allow_html=True)

    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

    # ── Chart panel helper — gives every chart a bordered "card" ──
    def chart_panel(title, fig, height=None):
        with st.container(border=True):
            st.markdown(f"**{title}**")
            fig.update_layout(
                template=TEMPLATE,
                margin=dict(l=10, r=10, t=10, b=10),
                height=height or 260,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                showlegend=fig.layout.showlegend if fig.layout.showlegend is not None else True,
                legend=dict(orientation="h", yanchor="bottom", y=-0.25, font=dict(size=9)),
            )
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    cond = data["conditions"]
    wf   = data["workforce"]
    gen  = data["gender"]
    stig = data["stigma"]
    bud  = data["budget"]
    reg  = data["regional"]

    # ── Row 1: big donut (left) + two stacked small charts (right) ─
    left, right = st.columns([1.3, 1])

    with left:
        fig_donut = px.pie(
            cond, values="estimated_cases_millions", names="condition",
            hole=0.55, color_discrete_sequence=COLORS,
        )
        fig_donut.update_traces(textposition="inside", textinfo="percent+label",
                                 textfont_size=10)
        chart_panel("Distribution of Mental Health Conditions (M cases)", fig_donut, height=420)

    with right:
        top_wf = wf.sort_values("gap_pct", ascending=False).head(5)
        fig_wf = px.bar(top_wf, x="gap_pct", y="category", orientation="h",
                         color="gap_pct", color_continuous_scale="Reds")
        fig_wf.update_layout(coloraxis_showscale=False, xaxis_title="", yaxis_title="")
        chart_panel("Biggest Workforce Gaps vs WHO Standard (%)", fig_wf, height=200)

        top_gender = gen.reindex(gen["female_to_male_ratio"].sub(1).abs().sort_values(ascending=False).index).head(5)
        fig_gen = px.bar(top_gender, x="condition", y=["male_prevalence_pct", "female_prevalence_pct"],
                          barmode="group", color_discrete_sequence=[BLUE, "#ec407a"])
        fig_gen.update_layout(xaxis_title="", yaxis_title="", xaxis_tickangle=-20)
        chart_panel("Gender Gap — Top Conditions (%)", fig_gen, height=200)

    # ── Row 2: budget trend (line) + stigma by region (bar) ────────
    col_a, col_b, col_c = st.columns(3)

    with col_a:
        fig_budget = px.line(bud, x="year", y="mental_health_budget_billion_ngn",
                              markers=True, color_discrete_sequence=[GREEN])
        fig_budget.update_layout(xaxis_title="", yaxis_title="₦ Billions")
        chart_panel("Mental Health Budget Over Time", fig_budget)

    with col_b:
        fig_stigma = px.bar(stig, x="country_region", y="perceived_stigma_pct",
                             color="perceived_stigma_pct", color_continuous_scale="Reds")
        fig_stigma.update_layout(coloraxis_showscale=False, xaxis_title="", yaxis_title="%",
                                  xaxis_tickangle=-25)
        chart_panel("Perceived Stigma by Region (%)", fig_stigma)

    with col_c:
        fig_reg = px.bar(reg.sort_values("psychiatrists_per_100k"),
                          x="psychiatrists_per_100k", y="country", orientation="h",
                          color="psychiatrists_per_100k", color_continuous_scale="RdYlGn")
        fig_reg.update_layout(coloraxis_showscale=False, xaxis_title="", yaxis_title="")
        chart_panel("Psychiatrists per 100K — Regional", fig_reg)

    st.markdown("---")
    st.info("Use the sidebar to drill into any section for the full breakdown, sources, and data tables.")

# ══════════════════════════════════════════════════════════════════
# SECTION 2 — PREVALENCE
# ══════════════════════════════════════════════════════════════════
elif section == "📈 Prevalence & Burden":
    st.markdown("## 📈 Prevalence & Burden of Mental Health in Nigeria")
    st.markdown("<span class='source-tag'>Sources: WHO-AIMS Nigeria, ScienceDirect 2021, Al Jazeera 2019, TC Health 2024</span>", unsafe_allow_html=True)
    st.markdown("---")

    df = data["prevalence"]

    col1, col2 = st.columns(2)

    with col1:
        fig = px.area(df, x="year", y="estimated_cases_millions",
                      title="Estimated Mental Health Cases Over Time (Millions)",
                      color_discrete_sequence=[BLUE],
                      template=TEMPLATE)
        fig.update_traces(fill="tozeroy", line_width=3)
        fig.update_layout(
            yaxis_title="Cases (Millions)",
            xaxis_title="Year",
            hovermode="x unified"
        )
        fig.add_annotation(x=2021, y=38, text="Mental Health<br>Act Passed",
                          arrowhead=2, arrowcolor=AMBER,
                          font=dict(color=AMBER, size=11))
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig2 = px.bar(df, x="year", y="prevalence_pct",
                      title="Prevalence Rate (% of Population)",
                      color="prevalence_pct",
                      color_continuous_scale="Reds",
                      template=TEMPLATE)
        fig2.update_layout(
            yaxis_title="Prevalence (%)",
            xaxis_title="Year",
            showlegend=False
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### Treatment Gap")
    st.markdown("<div class='warning-box'>📌 <strong>90% Treatment Gap:</strong> Nigeria's treatment gap has remained stubbornly at 90% for over a decade. This means 36 million of the 40 million affected Nigerians receive absolutely no mental health care. This is driven by workforce shortages, stigma, cost, and geographical barriers.</div>", unsafe_allow_html=True)

    fig3 = go.Figure()
    fig3.add_trace(go.Bar(name="Receiving Treatment",
                          x=df["year"],
                          y=100 - df["treatment_gap_pct"],
                          marker_color=GREEN))
    fig3.add_trace(go.Bar(name="Untreated (Treatment Gap)",
                          x=df["year"],
                          y=df["treatment_gap_pct"],
                          marker_color=RED))
    fig3.update_layout(
        barmode="stack",
        title="Treatment Gap vs Coverage — Nigeria (2010–2024)",
        yaxis_title="Percentage (%)",
        xaxis_title="Year",
        template=TEMPLATE,
        legend=dict(orientation="h", yanchor="bottom", y=1.02)
    )
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("<div class='insight-box'>💡 <strong>Key Insight:</strong> Nigeria's mental health prevalence rate rose from 12.6% in 2010 to 17.8% in 2024 — an increase of 5.2 percentage points in 14 years. This rise coincides with urbanisation, economic pressure, and the COVID-19 pandemic, yet funding and workforce have not kept pace.</div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# SECTION 3 — WORKFORCE
# ══════════════════════════════════════════════════════════════════
elif section == "👨‍⚕️ Workforce & Infrastructure":
    st.markdown("## 👨‍⚕️ Workforce & Infrastructure Gaps")
    st.markdown("<span class='source-tag'>Sources: WHO-AIMS Nigeria, Al Jazeera 2019, J Psychiatry Eket 2016, TC Health 2024</span>", unsafe_allow_html=True)
    st.markdown("---")

    df = data["workforce"]

    st.markdown("<div class='warning-box'>🚨 <strong>Critical Shortage:</strong> Nigeria has only 130 psychiatrists for 225 million people — a ratio of 0.06 per 100,000. The WHO recommends at least 1 per 100,000. Nigeria would need 2,250 psychiatrists to meet this minimum. It currently has 130. That is a 94% gap.</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        fig = go.Figure()
        fig.add_trace(go.Bar(name="Nigeria (Actual)",
                             y=df["category"],
                             x=df["per_100k_population"],
                             orientation="h",
                             marker_color=RED))
        fig.add_trace(go.Bar(name="WHO Recommended",
                             y=df["category"],
                             x=df["who_recommended_per_100k"],
                             orientation="h",
                             marker_color=BLUE,
                             opacity=0.5))
        fig.update_layout(
            barmode="overlay",
            title="Nigeria vs WHO Recommendation (per 100,000)",
            xaxis_title="Count per 100,000 Population",
            template=TEMPLATE,
            legend=dict(orientation="h", yanchor="bottom", y=1.02)
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig2 = px.bar(df, x="gap_pct", y="category",
                      orientation="h",
                      title="Gap Between Nigeria & WHO Standard (%)",
                      color="gap_pct",
                      color_continuous_scale="Reds",
                      template=TEMPLATE)
        fig2.update_layout(
            xaxis_title="Gap (%)",
            yaxis_title="",
            showlegend=False
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### Actual Numbers")
    st.dataframe(
        df[["category", "count_total", "per_100k_population",
            "who_recommended_per_100k", "gap_pct"]].rename(columns={
            "category": "Resource",
            "count_total": "Total Count",
            "per_100k_population": "Per 100K (Nigeria)",
            "who_recommended_per_100k": "Per 100K (WHO Min)",
            "gap_pct": "Gap (%)"
        }),
        use_container_width=True, hide_index=True
    )

    st.markdown("<div class='insight-box'>💡 <strong>The Eket Hospital Case:</strong> A 2016 study of a psychiatric hospital in oil-rich Eket, Rivers State found a doctor-to-patient ratio so severe that a single psychiatrist was responsible for hundreds of inpatients simultaneously. This is replicated across most of Nigeria's 8 psychiatric hospitals.</div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# SECTION 4 — GENDER
# ══════════════════════════════════════════════════════════════════
elif section == "⚧ Gender Analysis":
    st.markdown("## ⚧ Gender Analysis of Mental Health Conditions")
    st.markdown("<span class='source-tag'>Sources: Lagos State Mental Health Survey (Springer 2018), PubMed 5-year Retrospective 2011, PMC 2020, medRxiv 2020, PMC 2025</span>", unsafe_allow_html=True)
    st.markdown("---")

    df = data["gender"]

    col1, col2 = st.columns(2)

    with col1:
        fig = go.Figure()
        fig.add_trace(go.Bar(name="Male Prevalence (%)",
                             x=df["condition"],
                             y=df["male_prevalence_pct"],
                             marker_color=BLUE))
        fig.add_trace(go.Bar(name="Female Prevalence (%)",
                             x=df["condition"],
                             y=df["female_prevalence_pct"],
                             marker_color="#ec407a"))
        fig.update_layout(
            barmode="group",
            title="Prevalence by Gender and Condition (%)",
            yaxis_title="Prevalence (%)",
            xaxis_title="",
            template=TEMPLATE,
            xaxis_tickangle=-35,
            legend=dict(orientation="h", yanchor="bottom", y=1.02)
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        colors_ratio = ["#ec407a" if r > 1 else BLUE
                        for r in df["female_to_male_ratio"]]
        fig2 = px.bar(df, x="condition", y="female_to_male_ratio",
                      title="Female-to-Male Ratio by Condition",
                      template=TEMPLATE,
                      color="female_to_male_ratio",
                      color_continuous_scale="RdBu_r")
        fig2.add_hline(y=1.0, line_dash="dash",
                       line_color="white", opacity=0.5,
                       annotation_text="Equal (1.0)")
        fig2.update_layout(
            yaxis_title="Female : Male Ratio",
            xaxis_tickangle=-35,
            showlegend=False
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### 📊 Gender Insights")
    col3, col4 = st.columns(2)

    with col3:
        st.markdown("<div class='insight-box'>🔵 <strong>Male-dominated conditions:</strong><br>• Substance Use Disorders: 11.5% male vs 3.2% female<br>• Schizophrenia: 4.2% male vs 2.8% female<br><br>These are likely driven by higher rates of alcohol and drug use among Nigerian men, as well as different help-seeking behaviours.</div>", unsafe_allow_html=True)

    with col4:
        st.markdown("<div class='insight-box'>🔴 <strong>Female-dominated conditions:</strong><br>• PTSD: 6.8% female vs 3.5% male (ratio: 1.94)<br>• Depression: 14.7% female vs 8.2% male (ratio: 1.79)<br>• Anxiety: 12.3% female vs 7.1% male (ratio: 1.73)<br><br>Linked to gender-based violence, socioeconomic marginalisation, and reproductive health stress.</div>", unsafe_allow_html=True)

    fig3 = px.scatter(df, x="male_prevalence_pct",
                      y="female_prevalence_pct",
                      text="condition",
                      title="Male vs Female Prevalence — Scatter View",
                      template=TEMPLATE,
                      color="female_to_male_ratio",
                      color_continuous_scale="RdBu_r",
                      size=[10]*len(df))
    fig3.add_trace(go.Scatter(x=[0, 20], y=[0, 20],
                              mode="lines",
                              line=dict(color="white",
                                        dash="dash", width=1),
                              name="Equal line",
                              showlegend=True))
    fig3.update_traces(textposition="top center", selector=dict(mode="markers+text"))
    fig3.update_layout(
        xaxis_title="Male Prevalence (%)",
        yaxis_title="Female Prevalence (%)"
    )
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown("<span class='source-tag'>Points above the dashed line indicate female-dominated conditions; below indicates male-dominated.</span>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# SECTION 5 — STIGMA
# ══════════════════════════════════════════════════════════════════
elif section == "😔 Stigma & Help-Seeking":
    st.markdown("## 😔 Stigma & Help-Seeking Behaviour")
    st.markdown("<span class='source-tag'>Sources: PMC Systematic Review Africa 2023, PMC Ethiopia 2021, PMC Sub-Saharan HCW COVID 2021, WHO Atlas 2024</span>", unsafe_allow_html=True)
    st.markdown("---")

    df = data["stigma"]

    st.markdown("<div class='warning-box'>💔 <strong>Stigma is Nigeria's Second Crisis:</strong> 71.2% of Nigerians with mental illness experience perceived stigma — one of the highest rates in Africa. Only 10% of those with a mental health condition ever seek help. Cultural beliefs, community shame, religious framing of mental illness, and fear of discrimination all contribute to this devastating gap.</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        fig = go.Figure()
        fig.add_trace(go.Bar(name="Internalized Stigma (%)",
                             x=df["country_region"],
                             y=df["internalized_stigma_pct"],
                             marker_color=RED))
        fig.add_trace(go.Bar(name="Perceived Stigma (%)",
                             x=df["country_region"],
                             y=df["perceived_stigma_pct"],
                             marker_color=AMBER))
        fig.update_layout(
            barmode="group",
            title="Stigma Rates by Country/Region (%)",
            yaxis_title="Percentage (%)",
            template=TEMPLATE,
            xaxis_tickangle=-20,
            legend=dict(orientation="h", yanchor="bottom", y=1.02)
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig2 = px.bar(df, x="country_region", y="sought_help_pct",
                      title="% Who Actually Sought Professional Help",
                      color="sought_help_pct",
                      color_continuous_scale="Greens",
                      template=TEMPLATE)
        fig2.update_layout(
            yaxis_title="Help-Seeking Rate (%)",
            showlegend=False,
            xaxis_tickangle=-20
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### Stigma vs Help-Seeking Relationship")
    fig3 = px.scatter(df, x="perceived_stigma_pct",
                      y="sought_help_pct",
                      text="country_region",
                      title="Higher Stigma = Lower Help-Seeking",
                      color="internalized_stigma_pct",
                      color_continuous_scale="Reds",
                      size="perceived_stigma_pct",
                      template=TEMPLATE)
    fig3.update_traces(textposition="top center")
    fig3.update_layout(
        xaxis_title="Perceived Stigma (%)",
        yaxis_title="Help-Seeking Rate (%)"
    )
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("<div class='insight-box'>💡 <strong>The Stigma Trap:</strong> The data shows a clear inverse relationship — as perceived stigma increases, help-seeking decreases. Nigeria sits at the worst end of this spectrum: highest stigma (71.2%) and lowest help-seeking (10%). Culturally sensitive anti-stigma campaigns and community-based care models are urgently needed.</div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# SECTION 6 — BUDGET & POLICY
# ══════════════════════════════════════════════════════════════════
elif section == "💰 Budget & Policy Timeline":
    st.markdown("## 💰 Budget Allocation & Policy Timeline")
    st.markdown("<span class='source-tag'>Sources: Nigerian Health Journal 2026, The Lancet 2023, Lancet Psychiatry 2023, Nigeria Health Watch 2023, PMC 2024</span>", unsafe_allow_html=True)
    st.markdown("---")

    df = data["budget"]

    col1, col2 = st.columns(2)

    with col1:
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        fig.add_trace(go.Bar(x=df["year"],
                             y=df["mental_health_budget_billion_ngn"],
                             name="MH Budget (₦ Billions)",
                             marker_color=BLUE),
                      secondary_y=False)
        fig.add_trace(go.Scatter(x=df["year"],
                                 y=df["total_health_budget_billion_ngn"],
                                 name="Total Health Budget",
                                 line=dict(color=AMBER, width=2.5),
                                 mode="lines+markers"),
                      secondary_y=True)
        fig.update_layout(
            title="Mental Health vs Total Health Budget (₦ Billions)",
            template=TEMPLATE,
            legend=dict(orientation="h", yanchor="bottom", y=1.02)
        )
        fig.update_yaxes(title_text="MH Budget (₦B)", secondary_y=False)
        fig.update_yaxes(title_text="Total Health Budget (₦B)", secondary_y=True)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig2 = px.line(df, x="year", y="mental_health_usd_per_capita",
                       title="Mental Health Spending per Capita (USD)",
                       markers=True,
                       color_discrete_sequence=[GREEN],
                       template=TEMPLATE)
        fig2.update_traces(line_width=3, marker_size=10)
        fig2.add_hline(y=2.0, line_dash="dash", line_color="gray",
                       annotation_text="WHO Min: $2/capita")
        fig2.update_layout(yaxis_title="USD per Capita")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### 📅 Policy Timeline")
    policy_events = df[df["key_policy_event"] != "Pre-reform era"][
        ["year", "key_policy_event", "mental_health_budget_billion_ngn",
         "mental_health_pct_of_health"]
    ].rename(columns={
        "year": "Year",
        "key_policy_event": "Policy Event",
        "mental_health_budget_billion_ngn": "MH Budget (₦B)",
        "mental_health_pct_of_health": "% of Health Budget"
    })
    st.dataframe(policy_events, use_container_width=True, hide_index=True)

    st.markdown("<div class='warning-box'>⚠️ <strong>Budget Reality Check:</strong> Nigeria spends only $0.06–$0.08 USD per person per year on mental health. The WHO minimum recommended spend is $2 per capita. Nigeria spends 25–33× below this threshold. Despite passing the Mental Health Act in 2021 — a landmark achievement — the budget allocation has remained at approximately 0.30% of the health budget throughout the period studied.</div>", unsafe_allow_html=True)

    st.markdown("<div class='insight-box'>💡 <strong>The 2021 Turning Point:</strong> Nigeria's National Mental Health Act 2021 replaced the colonial-era Lunacy Act and introduced rights-based mental health care, community treatment provisions, and an oversight framework. However, implementation has been slow due to funding constraints, lack of trained personnel, and limited community infrastructure. The Lancet Psychiatry (2023) notes significant implementation challenges remain.</div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# SECTION 7 — REGIONAL COMPARISON
# ══════════════════════════════════════════════════════════════════
elif section == "🌍 Regional Comparison":
    st.markdown("## 🌍 Regional & Global Comparison")
    st.markdown("<span class='source-tag'>Sources: WHO Mental Health Atlas 2024, Health Pulse 2026, PMC Africa Systematic Review 2023</span>", unsafe_allow_html=True)
    st.markdown("---")

    df = data["regional"].dropna(subset=["population_millions"])

    col1, col2 = st.columns(2)

    with col1:
        df_sorted = data["regional"].sort_values("psychiatrists_per_100k")
        colors_list = [RED if c == "Nigeria" else
                       AMBER if c == "Africa Average" else
                       GREEN if c == "Global Average" else BLUE
                       for c in df_sorted["country"]]
        fig = px.bar(df_sorted, x="psychiatrists_per_100k", y="country",
                     orientation="h",
                     title="Psychiatrists per 100,000 Population",
                     color="psychiatrists_per_100k",
                     color_continuous_scale="RdYlGn",
                     template=TEMPLATE)
        fig.update_layout(showlegend=False,
                          xaxis_title="Psychiatrists per 100K")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        df_sorted2 = data["regional"].sort_values("treatment_gap_pct",
                                                   ascending=False)
        fig2 = px.bar(df_sorted2, x="treatment_gap_pct", y="country",
                      orientation="h",
                      title="Treatment Gap by Country (%)",
                      color="treatment_gap_pct",
                      color_continuous_scale="Reds",
                      template=TEMPLATE)
        fig2.update_layout(showlegend=False,
                           xaxis_title="Treatment Gap (%)")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### Budget Comparison")
    df_budget = data["regional"].sort_values("mh_budget_pct_health")
    fig3 = px.bar(df_budget, x="country", y="mh_budget_pct_health",
                  title="Mental Health Budget as % of Health Budget",
                  color="mh_budget_pct_health",
                  color_continuous_scale="Blues",
                  template=TEMPLATE)
    fig3.add_hline(y=5.0, line_dash="dash", line_color=AMBER,
                   annotation_text="WHO Recommendation: 5%")
    fig3.update_layout(yaxis_title="% of Health Budget",
                       showlegend=False)
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("<div class='insight-box'>💡 <strong>Regional Context:</strong> Nigeria is not alone in its mental health crisis — Sub-Saharan Africa broadly faces a treatment gap of 87%. However, Nigeria stands out for its scale: with 225 million people and only 130 psychiatrists, the absolute shortfall is larger than any other African nation. South Africa (budget: 5% of health) and Egypt (psychiatrists: 0.90 per 100K) show what investment can achieve.</div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# SECTION 8 — CONDITIONS
# ══════════════════════════════════════════════════════════════════
elif section == "🩺 Conditions Breakdown":
    st.markdown("## 🩺 Mental Health Conditions Breakdown")
    st.markdown("<span class='source-tag'>Sources: WHO-AIMS Nigeria, ScienceDirect 2021, TC Health 2024, Lagos State Mental Health Survey 2018</span>", unsafe_allow_html=True)
    st.markdown("---")

    df = data["conditions"]

    col1, col2 = st.columns(2)

    with col1:
        fig = px.pie(df, values="estimated_cases_millions",
                     names="condition",
                     title="Distribution of Mental Health Conditions (Millions)",
                     color_discrete_sequence=COLORS,
                     template=TEMPLATE,
                     hole=0.4)
        fig.update_traces(textposition="inside", textinfo="percent+label")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig2 = px.bar(df.sort_values("treatment_seeking_pct"),
                      x="treatment_seeking_pct", y="condition",
                      orientation="h",
                      title="Treatment-Seeking Rate by Condition (%)",
                      color="treatment_seeking_pct",
                      color_continuous_scale="Greens",
                      template=TEMPLATE)
        fig2.update_layout(showlegend=False,
                           xaxis_title="% Seeking Treatment",
                           yaxis_title="")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### Years Lived with Disability (Thousands)")
    fig3 = px.bar(df.sort_values("years_lived_disability_thousands",
                                  ascending=False),
                  x="condition",
                  y="years_lived_disability_thousands",
                  title="Disease Burden — Years Lived with Disability (YLD, Thousands)",
                  color="years_lived_disability_thousands",
                  color_continuous_scale="OrRd",
                  template=TEMPLATE)
    fig3.update_layout(
        yaxis_title="YLD (Thousands)",
        showlegend=False,
        xaxis_tickangle=-30
    )
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("### Full Data Table")
    st.dataframe(
        df.rename(columns={
            "condition": "Condition",
            "estimated_cases_millions": "Cases (M)",
            "pct_of_mh_cases": "% of MH Cases",
            "years_lived_disability_thousands": "YLD (000s)",
            "treatment_seeking_pct": "Treatment-Seeking (%)",
            "source": "Source"
        }),
        use_container_width=True, hide_index=True
    )

    st.markdown("<div class='insight-box'>💡 <strong>Depression & Anxiety Dominate:</strong> Together, depression (7M) and anxiety disorders (6.5M) account for 33.8% of all mental health cases in Nigeria. Yet treatment-seeking for depression is only 8% and anxiety is 6%. Substance use disorders — affecting 5.5M — have the lowest treatment-seeking rate at 5%, likely due to criminalisation and stigma.</div>", unsafe_allow_html=True)
