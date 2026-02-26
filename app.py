"""
🆘 Vulnerable People Finder — Disaster Management Tool
Built with Python + Streamlit + Folium + AI Scoring
Author: Open Source | GitHub Ready
"""

import streamlit as st
import json
import pandas as pd
import numpy as np

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Vulnerable People Finder",
    page_icon="🆘",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .main-header {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        padding: 2rem 2.5rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        color: white;
        border-left: 5px solid #e94560;
    }
    .main-header h1 { font-size: 2.2rem; font-weight: 700; margin: 0; }
    .main-header p  { font-size: 1rem; color: #a8b2d8; margin: 0.4rem 0 0; }

    .metric-card {
        background: white;
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        box-shadow: 0 2px 12px rgba(0,0,0,0.08);
        border-left: 4px solid;
        margin-bottom: 1rem;
    }
    .metric-card.red   { border-color: #e94560; }
    .metric-card.orange{ border-color: #ff6b35; }
    .metric-card.blue  { border-color: #2196f3; }
    .metric-card.green { border-color: #4caf50; }
    .metric-card h3 { font-size: 2rem; font-weight: 700; margin: 0; }
    .metric-card p  { font-size: 0.82rem; color: #666; margin: 0.2rem 0 0; text-transform: uppercase; letter-spacing: 0.5px; }

    .risk-badge {
        display: inline-block;
        padding: 4px 14px;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .risk-critical { background: #ffeef0; color: #c62828; }
    .risk-high     { background: #fff3e0; color: #e65100; }
    .risk-medium   { background: #fff8e1; color: #f57f17; }
    .risk-low      { background: #e8f5e9; color: #2e7d32; }

    .zone-card {
        background: white;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.8rem;
        box-shadow: 0 1px 8px rgba(0,0,0,0.07);
        border: 1px solid #f0f0f0;
    }

    .stButton > button {
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.2s;
    }

    .sidebar-section {
        background: #f8f9ff;
        border-radius: 10px;
        padding: 1rem;
        margin-bottom: 1rem;
    }
    
    .alert-box {
        background: linear-gradient(135deg, #e94560, #c62828);
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    .alert-box h4 { margin: 0 0 0.3rem; font-size: 1rem; }
    .alert-box p  { margin: 0; font-size: 0.85rem; opacity: 0.9; }
</style>
""", unsafe_allow_html=True)

# ── Data generation ────────────────────────────────────────────────────────────
from utils.data_generator import generate_sample_zones, get_states
from utils.vulnerability_engine import compute_vulnerability_score
from utils.map_builder import build_folium_map
from utils.report_generator import generate_report_html
from utils.scenario_engine import run_scenario
import streamlit.components.v1 as components

# ── Session state ──────────────────────────────────────────────────────────────
if "selected_state" not in st.session_state:
    st.session_state.selected_state = "All India"
if "zones" not in st.session_state:
    st.session_state.zones = generate_sample_zones(st.session_state.selected_state)
if "selected_zone" not in st.session_state:
    st.session_state.selected_zone = None
if "disaster_type" not in st.session_state:
    st.session_state.disaster_type = "Flood"

# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1>🆘 Vulnerable People Finder</h1>
    <p>AI-powered disaster vulnerability mapping · Identify · Prioritize · Evacuate</p>
</div>
""", unsafe_allow_html=True)

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Control Panel")

    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    st.markdown("**🌪️ Disaster Type**")
    disaster_type = st.selectbox(
        "", ["Flood", "Earthquake", "Cyclone", "Heatwave", "Landslide"],
        index=["Flood","Earthquake","Cyclone","Heatwave","Landslide"].index(st.session_state.disaster_type),
        label_visibility="collapsed"
    )
    st.session_state.disaster_type = disaster_type
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    st.markdown("**📍 Select State / UT**")
    all_states = get_states()
    selected_state = st.selectbox(
        "", all_states,
        index=all_states.index(st.session_state.selected_state),
        label_visibility="collapsed"
    )
    if selected_state != st.session_state.selected_state:
        st.session_state.selected_state = selected_state
        st.session_state.zones = generate_sample_zones(selected_state)
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📂 Upload Your Data")
    uploaded_file = st.file_uploader(
        "Upload CSV / GeoJSON / Shapefile",
        type=["csv", "geojson", "json"],
        help="Upload your own census or survey data"
    )
    if uploaded_file:
        st.success("✅ File uploaded! Processing...")
        try:
            if uploaded_file.name.endswith(".csv"):
                df = pd.read_csv(uploaded_file)
                st.dataframe(df.head(5))
                st.info("CSV loaded. Map integration available in full version.")
            elif uploaded_file.name.endswith((".geojson", ".json")):
                geojson_data = json.load(uploaded_file)
                st.json(geojson_data, expanded=False)
                st.info("GeoJSON loaded. Overlay available in full version.")
        except Exception as e:
            st.error(f"Error reading file: {e}")

    st.markdown("---")
    st.markdown("### 🎚️ Vulnerability Weights")
    st.caption("Adjust how much each factor matters")
    w_age      = st.slider("👴 Elderly Population",  0, 100, 30)
    w_disability = st.slider("♿ Disability Rate",    0, 100, 25)
    w_poverty  = st.slider("💰 Poverty Index",       0, 100, 20)
    w_distance = st.slider("🏥 Distance from Hospital", 0, 100, 15)
    w_flood    = st.slider("🌊 Flood History",       0, 100, 10)

    weights = {
        "elderly": w_age,
        "disability": w_disability,
        "poverty": w_poverty,
        "hospital_distance": w_distance,
        "flood_history": w_flood,
    }

    st.markdown("---")
    if st.button("🔄 Regenerate Sample Data", use_container_width=True):
        st.session_state.zones = generate_sample_zones(
            state=st.session_state.selected_state,
            seed=np.random.randint(0, 999)
        )
        st.rerun()

# ── Compute scores with current weights ───────────────────────────────────────
zones = st.session_state.zones
zones = compute_vulnerability_score(zones, weights, disaster_type)

# ── Summary Metrics ────────────────────────────────────────────────────────────
total_pop     = int(sum(z["population"] for z in zones))
critical_zones= sum(1 for z in zones if z["risk_level"] == "Critical")
high_zones    = sum(1 for z in zones if z["risk_level"] == "High")
total_vulnerable = int(sum(z["vulnerable_count"] for z in zones))

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f"""<div class="metric-card red">
        <h3>{total_pop:,}</h3><p>Total Population Mapped</p></div>""", unsafe_allow_html=True)
with c2:
    st.markdown(f"""<div class="metric-card orange">
        <h3>{total_vulnerable:,}</h3><p>Vulnerable Individuals</p></div>""", unsafe_allow_html=True)
with c3:
    st.markdown(f"""<div class="metric-card red">
        <h3>{critical_zones}</h3><p>Critical Risk Zones</p></div>""", unsafe_allow_html=True)
with c4:
    st.markdown(f"""<div class="metric-card blue">
        <h3>{high_zones}</h3><p>High Risk Zones</p></div>""", unsafe_allow_html=True)

st.markdown("---")

# ── Main Layout ────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🗺️ Vulnerability Map",
    "📊 Zone Analysis",
    "🚨 Evacuation Planner",
    "🔬 What-If Simulator",
    "📄 Export Report"
])

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 1 — MAP
# ═══════════════════════════════════════════════════════════════════════════════
with tab1:
    col_map, col_legend = st.columns([3, 1])
    
    with col_legend:
        st.markdown("### 🗺️ Map Legend")
        st.markdown("""
        <div style='background:#fff;padding:1rem;border-radius:10px;box-shadow:0 1px 8px rgba(0,0,0,0.1)'>
            <div style='display:flex;align-items:center;gap:8px;margin-bottom:8px'>
                <div style='width:20px;height:20px;border-radius:50%;background:#c62828'></div>
                <span style='font-size:0.85rem'><b>Critical</b> (Score 75–100)</span>
            </div>
            <div style='display:flex;align-items:center;gap:8px;margin-bottom:8px'>
                <div style='width:20px;height:20px;border-radius:50%;background:#ff6b35'></div>
                <span style='font-size:0.85rem'><b>High</b> (Score 50–74)</span>
            </div>
            <div style='display:flex;align-items:center;gap:8px;margin-bottom:8px'>
                <div style='width:20px;height:20px;border-radius:50%;background:#ffc107'></div>
                <span style='font-size:0.85rem'><b>Medium</b> (Score 25–49)</span>
            </div>
            <div style='display:flex;align-items:center;gap:8px'>
                <div style='width:20px;height:20px;border-radius:50%;background:#4caf50'></div>
                <span style='font-size:0.85rem'><b>Low</b> (Score 0–24)</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### ℹ️ Disaster Mode")
        st.info(f"**{disaster_type}** weights applied. Vulnerability scores recalculated for this disaster type.")

        st.markdown("### 📌 Zone Count")
        df_zones = pd.DataFrame(zones)
        risk_counts = df_zones["risk_level"].value_counts().reset_index()
        risk_counts.columns = ["Risk Level", "Count"]
        st.dataframe(risk_counts, hide_index=True)

    with col_map:
        m = build_folium_map(zones, disaster_type)
        map_html = m._repr_html_()
        components.html(map_html, height=560)

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 2 — ZONE ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("### 📊 Zone-by-Zone Vulnerability Breakdown")

    df = pd.DataFrame(zones).sort_values("vulnerability_score", ascending=False)

    col_filter1, col_filter2, col_filter3 = st.columns(3)
    with col_filter1:
        risk_filter = st.multiselect("Filter by Risk", ["Critical","High","Medium","Low"],
                                      default=["Critical","High","Medium","Low"])
    with col_filter2:
        min_pop = st.number_input("Min Population", value=0, step=500)
    with col_filter3:
        sort_col = st.selectbox("Sort by", ["vulnerability_score","population","vulnerable_count","elderly_count"])

    df_filtered = df[df["risk_level"].isin(risk_filter) & (df["population"] >= min_pop)]
    df_filtered = df_filtered.sort_values(sort_col, ascending=False)

    for _, row in df_filtered.iterrows():
        risk_class = row["risk_level"].lower()
        st.markdown(f"""
        <div class="zone-card">
            <div style="display:flex;justify-content:space-between;align-items:center">
                <div>
                    <b style="font-size:1.05rem">{row['name']}</b>
                    <span class="risk-badge risk-{risk_class}" style="margin-left:10px">{row['risk_level']}</span>
                </div>
                <div style="text-align:right">
                    <b style="font-size:1.4rem;color:#e94560">{row['vulnerability_score']:.0f}</b>
                    <span style="font-size:0.8rem;color:#888"> / 100</span>
                </div>
            </div>
            <div style="display:flex;gap:2rem;margin-top:0.6rem;flex-wrap:wrap">
                <span style="font-size:0.83rem">👥 <b>{int(row['population']):,}</b> Total</span>
                <span style="font-size:0.83rem">⚠️ <b>{int(row['vulnerable_count']):,}</b> Vulnerable</span>
                <span style="font-size:0.83rem">👴 <b>{int(row['elderly_count']):,}</b> Elderly</span>
                <span style="font-size:0.83rem">♿ <b>{int(row['disabled_count']):,}</b> Disabled</span>
                <span style="font-size:0.83rem">💰 Poverty: <b>{row['poverty_rate']:.0f}%</b></span>
                <span style="font-size:0.83rem">🏥 Hospital: <b>{row['hospital_distance_km']:.1f} km</b></span>
            </div>
            <div style="margin-top:0.6rem">
                <div style="background:#f0f0f0;border-radius:6px;height:8px;overflow:hidden">
                    <div style="background:{'#c62828' if row['risk_level']=='Critical' else '#ff6b35' if row['risk_level']=='High' else '#ffc107' if row['risk_level']=='Medium' else '#4caf50'};
                    width:{row['vulnerability_score']}%;height:100%;border-radius:6px;transition:width 0.5s"></div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📈 Visual Charts")

    import plotly.express as px
    import plotly.graph_objects as go

    c1, c2 = st.columns(2)
    with c1:
        fig = px.bar(df_filtered.head(15), x="name", y="vulnerability_score",
                     color="risk_level",
                     color_discrete_map={"Critical":"#c62828","High":"#ff6b35","Medium":"#ffc107","Low":"#4caf50"},
                     title="Vulnerability Scores by Zone")
        fig.update_layout(xaxis_tickangle=-45, height=350)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        fig2 = px.scatter(df_filtered, x="poverty_rate", y="vulnerability_score",
                          size="population", color="risk_level",
                          color_discrete_map={"Critical":"#c62828","High":"#ff6b35","Medium":"#ffc107","Low":"#4caf50"},
                          hover_name="name", title="Poverty Rate vs Vulnerability Score")
        fig2.update_layout(height=350)
        st.plotly_chart(fig2, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        fig3 = px.pie(df, names="risk_level", values="population",
                      color="risk_level",
                      color_discrete_map={"Critical":"#c62828","High":"#ff6b35","Medium":"#ffc107","Low":"#4caf50"},
                      title="Population by Risk Level")
        st.plotly_chart(fig3, use_container_width=True)

    with c4:
        fig4 = px.bar(df_filtered.head(15), x="name",
                      y=["elderly_count","disabled_count"],
                      title="Vulnerable Groups by Zone",
                      barmode="stack",
                      color_discrete_map={"elderly_count":"#2196f3","disabled_count":"#9c27b0"})
        fig4.update_layout(xaxis_tickangle=-45, height=350)
        st.plotly_chart(fig4, use_container_width=True)

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 3 — EVACUATION PLANNER
# ═══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("### 🚨 Evacuation Priority Planner")
    st.info("Select a zone to generate AI-powered evacuation recommendations")

    df_sorted = pd.DataFrame(zones).sort_values("vulnerability_score", ascending=False)
    zone_names = df_sorted["name"].tolist()

    selected = st.selectbox("📍 Select Zone", zone_names)
    zone_data = next(z for z in zones if z["name"] == selected)

    col_info, col_plan = st.columns([1, 2])

    with col_info:
        risk = zone_data["risk_level"]
        color = {"Critical":"#c62828","High":"#ff6b35","Medium":"#ffc107","Low":"#4caf50"}[risk]
        st.markdown(f"""
        <div style='background:{color};color:white;padding:1.5rem;border-radius:12px;text-align:center'>
            <div style='font-size:0.8rem;text-transform:uppercase;letter-spacing:1px'>Vulnerability Score</div>
            <div style='font-size:3.5rem;font-weight:700'>{zone_data['vulnerability_score']:.0f}</div>
            <div style='font-size:1rem'>{risk} Risk</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("**Zone Statistics**")
        stats = {
            "👥 Total Population": f"{int(zone_data['population']):,}",
            "⚠️ Vulnerable": f"{int(zone_data['vulnerable_count']):,}",
            "👴 Elderly": f"{int(zone_data['elderly_count']):,}",
            "♿ Disabled": f"{int(zone_data['disabled_count']):,}",
            "👶 Children <5": f"{int(zone_data.get('children_count',0)):,}",
            "💰 Poverty Rate": f"{zone_data['poverty_rate']:.0f}%",
            "🏥 Nearest Hospital": f"{zone_data['hospital_distance_km']:.1f} km",
            "🌊 Flood History": f"{zone_data.get('flood_history_score',0):.0f}/10",
        }
        for k, v in stats.items():
            st.markdown(f"<div style='display:flex;justify-content:space-between;padding:4px 0;border-bottom:1px solid #f0f0f0'><span style='color:#666'>{k}</span><b>{v}</b></div>", unsafe_allow_html=True)

    with col_plan:
        from utils.evacuation_ai import generate_evacuation_plan
        plan = generate_evacuation_plan(zone_data, disaster_type)

        st.markdown("#### 📋 Evacuation Action Plan")
        st.markdown(f"""
        <div class="alert-box">
            <h4>⚡ Priority Level: {plan['priority']}</h4>
            <p>{plan['summary']}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("**🔢 Recommended Evacuation Sequence**")
        for i, step in enumerate(plan["steps"], 1):
            st.markdown(f"""
            <div style='display:flex;gap:12px;align-items:flex-start;margin-bottom:10px'>
                <div style='background:#e94560;color:white;border-radius:50%;width:28px;height:28px;display:flex;align-items:center;justify-content:center;font-weight:700;flex-shrink:0;font-size:0.85rem'>{i}</div>
                <div style='background:#f8f9ff;border-radius:8px;padding:10px 14px;flex:1'>{step}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("**🚛 Resource Requirements**")
        rc1, rc2, rc3 = st.columns(3)
        with rc1:
            st.metric("🚑 Ambulances", plan["resources"]["ambulances"])
        with rc2:
            st.metric("🚌 Buses", plan["resources"]["buses"])
        with rc3:
            st.metric("🏕️ Shelter Beds", plan["resources"]["shelter_beds"])

        st.markdown("**📢 Emergency Broadcast Message**")
        st.text_area("Ready to send via SMS/PA system:", plan["broadcast_message"], height=100)

        st.markdown("**🌐 Multilingual Alert**")
        lang_col1, lang_col2 = st.columns(2)
        with lang_col1:
            st.text_area("Hindi", plan["alerts"]["hindi"], height=80)
        with lang_col2:
            st.text_area("Tamil / Regional", plan["alerts"]["regional"], height=80)

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 4 — WHAT-IF SIMULATOR
# ═══════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown("### 🔬 What-If Disaster Scenario Simulator")
    st.info("Simulate a disaster event and see which vulnerable populations are affected")

    s_col1, s_col2 = st.columns([1, 2])
    with s_col1:
        sim_disaster = st.selectbox("Disaster Type", ["Flood","Earthquake","Cyclone","Heatwave","Landslide"], key="sim_dis")
        sim_severity = st.select_slider("Severity", ["Minor","Moderate","Severe","Catastrophic"], value="Severe")
        sim_radius   = st.slider("Affected Radius (km)", 5, 100, 30)
        epicenter    = st.selectbox("Epicenter Zone", [z["name"] for z in zones])
        run_sim      = st.button("▶️ Run Simulation", use_container_width=True, type="primary")

    with s_col2:
        if run_sim:
            results = run_scenario(zones, epicenter, sim_radius, sim_severity, sim_disaster)

            st.markdown(f"""
            <div class="alert-box">
                <h4>🔴 Simulation Result — {sim_disaster} ({sim_severity})</h4>
                <p>Epicenter: {epicenter} · Radius: {sim_radius} km</p>
            </div>
            """, unsafe_allow_html=True)

            r1, r2, r3, r4 = st.columns(4)
            r1.metric("Zones Affected",    results["zones_affected"])
            r2.metric("People at Risk",    f"{results['total_at_risk']:,}")
            r3.metric("Critical Evacuees", f"{results['critical_evacuees']:,}")
            r4.metric("Estimated Hours",   results["evacuation_hours"])

            st.markdown("**Affected Zones by Priority:**")
            for z in results["affected_zones"]:
                pct = z['overlap_pct']
                st.markdown(f"""
                <div style='display:flex;justify-content:space-between;align-items:center;padding:8px 12px;background:#fff;border-radius:8px;margin-bottom:6px;box-shadow:0 1px 4px rgba(0,0,0,0.07)'>
                    <span><b>{z['name']}</b> · {z['risk_level']}</span>
                    <span style='color:#e94560;font-weight:600'>{pct:.0f}% overlap · {int(z['vulnerable_count']):,} vulnerable</span>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("**Resource Demand vs Available:**")
            import plotly.graph_objects as go
            fig_sim = go.Figure(data=[
                go.Bar(name="Required",  x=["Ambulances","Buses","Doctors","Shelter Beds"],
                       y=results["resources_required"], marker_color="#e94560"),
                go.Bar(name="Available", x=["Ambulances","Buses","Doctors","Shelter Beds"],
                       y=results["resources_available"], marker_color="#4caf50"),
            ])
            fig_sim.update_layout(barmode="group", height=300)
            st.plotly_chart(fig_sim, use_container_width=True)
        else:
            st.markdown("""
            <div style='text-align:center;padding:3rem;color:#aaa'>
                <div style='font-size:3rem'>🔬</div>
                <p>Configure your scenario on the left and click <b>Run Simulation</b></p>
            </div>
            """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 5 — EXPORT
# ═══════════════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown("### 📄 Export Emergency Report")

    exp_col1, exp_col2 = st.columns(2)
    with exp_col1:
        export_zone = st.selectbox("Select Zone for Detailed Report",
                                   ["All Zones (Summary)"] + [z["name"] for z in zones])
        include_map  = st.checkbox("Include Map Reference", value=True)
        include_evac = st.checkbox("Include Evacuation Plan", value=True)
    with exp_col2:
        report_format = st.radio("Report Format", ["HTML Report", "CSV Data", "GeoJSON"])
        authority_name = st.text_input("Authority / Department Name", "District Disaster Management Authority")

    if st.button("📥 Generate Report", type="primary", use_container_width=True):
        if report_format == "CSV Data":
            df_export = pd.DataFrame(zones).sort_values("vulnerability_score", ascending=False)
            csv = df_export.to_csv(index=False)
            st.download_button("⬇️ Download CSV", csv, "vulnerability_report.csv", "text/csv")
            st.dataframe(df_export)

        elif report_format == "GeoJSON":
            features = []
            for z in zones:
                features.append({
                    "type": "Feature",
                    "geometry": {"type": "Point", "coordinates": [z["lon"], z["lat"]]},
                    "properties": {k: v for k, v in z.items() if k not in ["lat","lon"]}
                })
            geojson = {"type": "FeatureCollection", "features": features}
            st.download_button("⬇️ Download GeoJSON",
                               json.dumps(geojson, indent=2),
                               "vulnerability_data.geojson", "application/json")
            st.code(json.dumps(geojson, indent=2)[:1000] + "\n... [truncated]")

        else:  # HTML Report
            zone_filter = None if export_zone == "All Zones (Summary)" else export_zone
            html_report = generate_report_html(zones, disaster_type, authority_name, zone_filter)
            st.download_button("⬇️ Download HTML Report", html_report,
                               "emergency_report.html", "text/html")
            st.success("✅ Report generated! Click above to download.")
            with st.expander("Preview Report"):
                components.html(html_report, height=600, scrolling=True)

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style='text-align:center;color:#aaa;font-size:0.82rem;padding:1rem 0'>
    🆘 Vulnerable People Finder · Open Source · Built for Disaster Management Authorities
    <br>Data: OpenStreetMap · WorldPop · GADM · NDMA · Sample data shown for demo
</div>
""", unsafe_allow_html=True)
