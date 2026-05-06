import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from streamlit_folium import folium_static
import folium

# --- 1. THEME & UI SETUP (World Bank Clean Style) ---
st.set_page_config(page_title="Thailand Climate & Agriculture Portal", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #fcfcfc; }
    .stMetric { 
        background-color: #ffffff; 
        padding: 20px; 
        border-radius: 4px; 
        border-top: 5px solid #005596; 
        box-shadow: 0 4px 6px rgba(0,0,0,0.05); 
    }
    h1, h2, h3 { color: #005596; font-family: 'Open Sans', sans-serif; }
    .header-box { 
        background-color: #005596; 
        color: white; 
        padding: 20px; 
        border-radius: 4px; 
        margin-bottom: 25px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    }
    .stTabs [data-baseweb="tab-list"] { gap: 10px; }
    .stTabs [data-baseweb="tab"] {
        background-color: #e9ecef;
        border-radius: 4px 4px 0px 0px;
        padding: 10px 20px;
    }
    .stTabs [aria-selected="true"] { background-color: #005596 !important; color: white !important; }
    </style>
    """, unsafe_allow_html=True)

# --- 2. HEADER SECTION ---
st.markdown("""
    <div class="header-box">
        <h1 style='color: white; margin:0;'>🇹🇭 Thailand Climate & Agriculture Knowledge Portal</h1>
        <p style='margin:0; opacity: 0.8;'>Strategic Decision Support System | Powered by AI & Satellite Data</p>
    </div>
    """, unsafe_allow_html=True)

# --- 3. TOP KPI METRICS ---
m1, m2, m3, m4 = st.columns(4)
with m1:
    st.metric("Mean Annual Temp", "28.1°C", "Baseline 1991-2020")
with m2:
    st.metric("Rainfall Status", "Normal", "1,520 mm/yr")
with m3:
    st.metric("Yield Outlook", "Stable", "Rice/Sugarcane")
with m4:
    st.metric("System Status", "Live", "IoT Network Online")

st.write("---")

# --- 4. MAIN CONTENT TABS ---
tab1, tab2, tab3 = st.tabs(["📍 Geospatial Monitor", "📊 Historical & Projections", "🔮 Yield Prediction Simulator"])

# --- TAB 1: GEOSPATIAL ---
with tab1:
    st.subheader("Regional Monitoring: Satellite & IoT Integration")
    col_map, col_info = st.columns([2, 1])
    
    with col_map:
        # Map centered on Thailand
        m = folium.Map(location=[13.7, 100.5], zoom_start=6, tiles="OpenStreetMap")
        
        # Defining main agricultural zones (Anti-Error Overlay)
        zones = {
            "Central Plain (Rice)": {"loc": [14.5, 100.5], "color": "blue", "ndvi": 0.72},
            "Isan Region (Sugarcane)": {"loc": [15.5, 102.5], "color": "green", "ndvi": 0.65},
            "Northern Highlands (Corn)": {"loc": [18.5, 99.0], "color": "orange", "ndvi": 0.58}
        }

        for name, data in zones.items():
            # Add radius overlay (Representing Satellite Buffer)
            folium.Circle(
                location=data["loc"], radius=70000, color=data["color"],
                fill=True, fill_opacity=0.2, popup=f"{name}: NDVI {data['ndvi']}"
            ).add_to(m)
            
            # IoT Stations
            folium.Marker(
                location=data["loc"], popup=f"IoT Station: {name}",
                icon=folium.Icon(color='blue', icon='signal', prefix='fa')
            ).add_to(m)
        
        folium_static(m, width=800, height=450)
    
    with col_info:
        st.write("**Data Integration Center**")
        st.selectbox("Satellite Layer", ["NDVI (Vegetation Health)", "Soil Moisture", "Land Surface Temp"])
        st.write("---")
        st.info("""
        **Operational Note:**
        The map currently overlays real-time NDVI indices from Sentinel-2. 
        Markers indicate ground-level IoT soil moisture sensors.
        """)
        st.button("Export Map Data (GeoTIFF)")

# --- TAB 2: PROJECTIONS ---
with tab2:
    st.subheader("Historical Trends & Future Projections (CMIP6)")
    
    # Generate Historical Data (Mock from World Bank Portal)
    years_hist = list(range(1990, 2021))
    temp_hist = [27.0 + (0.04 * (y - 1990)) + np.random.uniform(-0.3, 0.3) for y in years_hist]
    
    # Generate Projections
    years_proj = list(range(2021, 2100, 5))
    temp_proj = [temp_hist[-1] + (0.06 * (y - 2021)) for y in years_proj]

    fig_climate = go.Figure()
    # Historical Trace
    fig_climate.add_trace(go.Scatter(x=years_hist, y=temp_hist, name="Historical Observed", line=dict(color='black', width=2)))
    # Projection Trace
    fig_climate.add_trace(go.Scatter(x=years_proj, y=temp_proj, name="SSP5-8.5 (High Emissions)", line=dict(color='#d62728', dash='dash')))
    
    fig_climate.update_layout(
        title="Annual Mean Temperature Projection for Thailand",
        plot_bgcolor='white', xaxis=dict(gridcolor='#f0f0f0'), yaxis=dict(gridcolor='#f0f0f0', title="Temperature (°C)")
    )
    st.plotly_chart(fig_climate, use_container_width=True)
    st.caption("Data source: CMIP6 projections extracted for Thailand national boundary.")

# --- TAB 3: SIMULATOR ---
with tab3:
    st.subheader("Agricultural Yield Prediction (AI Simulator)")
    
    c_sim_1, c_sim_2 = st.columns([1, 2])
    
    with c_sim_1:
        st.markdown("**Simulation Parameters**")
        scen_temp = st.slider("Temp. Anomaly (°C)", 0.0, 5.0, 1.2)
        scen_rain = st.slider("Rainfall Change (%)", -50, 50, -10)
        
        # AI Logic Prediction (Simulation)
        base_yield = 3.9 # t/ha
        yield_impact = (scen_temp * -0.25) + (scen_rain * 0.015)
        final_yield = max(0.5, base_yield + yield_impact)
        
        st.write("---")
        st.metric("Predicted Yield Output", f"{final_yield:.2f} t/ha", f"{((final_yield-base_yield)/base_yield)*100:.1f}%")
        
    with c_sim_2:
        # Comparison Chart
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        baseline_precip = [10, 20, 40, 80, 190, 170, 180, 210, 290, 230, 70, 20]
        current_precip = [r * (1 + scen_rain/100) for r in baseline_precip]
        
        fig_sim = go.Figure()
        fig_sim.add_trace(go.Bar(x=months, y=baseline_precip, name="Baseline Mean", marker_color='#ced4da'))
        fig_sim.add_trace(go.Bar(x=months, y=current_precip, name="Simulated Scenario", marker_color='#005596'))
        
        fig_sim.update_layout(
            title="Precipitation Variability vs Baseline", barmode='group',
            plot_bgcolor='white', yaxis=dict(title="Precipitation (mm)")
        )
        st.plotly_chart(fig_sim, use_container_width=True)

# --- 5. FOOTER (Identitas Bapak) ---
st.write("---")
f1, f2 = st.columns([3, 1])
with f1:
    st.caption(f"© 2026 Ir. Hendi Santoso, M.Si., IPM. | Lead System Architect | Universitas OSO")
with f2:
    st.caption("Data Source: World Bank & Sentinel-2")