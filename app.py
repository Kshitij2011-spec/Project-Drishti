import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import json
import os

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Project Drishti – Aadhaar MBU Monitoring Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# CUSTOM CSS FOR PROFESSIONAL STYLING
# =====================================================

st.markdown("""
    <style>
    /* Global Styling */
    .main {
        padding: 1rem 2rem;
    }
    
    /* Header Styling */
    .dashboard-header {
        text-align: center;
        padding: 2rem 0 1rem 0;
        border-bottom: 3px solid #1f77b4;
        margin-bottom: 2rem;
    }
    
    .dashboard-title {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 0.5rem;
    }
    
    .dashboard-subtitle {
        font-size: 1.1rem;
        color: #666;
        margin-top: 0;
    }
    
    /* KPI Card Styling */
    .kpi-card {
        background: linear-gradient(135deg, #f8f9fa 0%, #ffffff 100%);
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        border-left: 5px solid #1f77b4;
        min-height: 160px;
        transition: transform 0.2s;
    }
    
    .kpi-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.15);
    }
    
    .kpi-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    
    .kpi-value {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin: 0.5rem 0;
    }
    
    .kpi-label {
        font-size: 0.95rem;
        color: #666;
        font-weight: 500;
        margin-bottom: 0.3rem;
    }
    
    .kpi-delta {
        font-size: 0.85rem;
        font-weight: 600;
        margin-top: 0.5rem;
    }
    
    .delta-positive {
        color: #2ca02c;
    }
    
    .delta-negative {
        color: #d62728;
    }
    
    .delta-neutral {
        color: #666;
    }
    
    /* Section Styling */
    .section-header {
        font-size: 1.8rem;
        font-weight: bold;
        color: #1f77b4;
        margin: 2rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #e0e0e0;
    }
    
    /* Filter Container */
    .filter-container {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0 2rem 0;
        border: 1px solid #dee2e6;
    }
    
    .filter-info {
        background: #e8f4f8;
        color: #1f77b4;
        padding: 0.8rem 1.2rem;
        border-radius: 8px;
        margin-top: 1rem;
        font-weight: 600;
        text-align: center;
    }
    
    /* Risk Level Badges */
    .risk-critical {
        background-color: #ffcccc;
        color: #d32f2f;
        padding: 0.3rem 0.8rem;
        border-radius: 5px;
        font-weight: bold;
    }
    
    .risk-high {
        background-color: #ffe6cc;
        color: #f57c00;
        padding: 0.3rem 0.8rem;
        border-radius: 5px;
        font-weight: bold;
    }
    
    .risk-low {
        background-color: #ccffcc;
        color: #2e7d32;
        padding: 0.3rem 0.8rem;
        border-radius: 5px;
        font-weight: bold;
    }
    
    /* Footer Styling */
    .dashboard-footer {
        text-align: center;
        padding: 2rem 0;
        margin-top: 3rem;
        border-top: 2px solid #e0e0e0;
        color: #666;
    }
    
    /* Download Button Styling */
    .stDownloadButton button {
        background-color: #1f77b4;
        color: white;
        font-weight: 600;
        border-radius: 8px;
        padding: 0.5rem 2rem;
        border: none;
    }
    
    .stDownloadButton button:hover {
        background-color: #155a8a;
    }
    
    /* Success/Info boxes */
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    
    /* Map metrics */
    .map-metric {
        background: white;
        border-radius: 8px;
        padding: 1rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        text-align: center;
    }
    
    .map-metric-value {
        font-size: 2rem;
        font-weight: bold;
        color: #1f77b4;
    }
    
    .map-metric-label {
        font-size: 0.9rem;
        color: #666;
        margin-top: 0.3rem;
    }
    </style>
""", unsafe_allow_html=True)

# =====================================================
# DATA LOADING FUNCTIONS
# =====================================================

@st.cache_data
def load_data():
    """Load district metrics from CSV"""
    try:
        df = pd.read_csv("outputs/district_metrics.csv")
        return df
    except FileNotFoundError:
        st.error("⚠️ Data file not found. Please run analysis.py first.")
        st.stop()

@st.cache_data
def load_geojson():
    """Load India districts GeoJSON"""
    geojson_path = "data/india_districts.geojson"
    if os.path.exists(geojson_path):
        try:
            with open(geojson_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return None
    return None

# Load data
df = load_data()
india_geo = load_geojson()

# =====================================================
# HEADER SECTION
# =====================================================

st.markdown("""
    <div class="dashboard-header">
        <div class="dashboard-title">📊 Project Drishti – Aadhaar MBU Monitoring Dashboard</div>
        <div class="dashboard-subtitle">
            Operational Proxy Model (2025) | Monitoring Mandatory Biometric Update Coverage Across India
        </div>
    </div>
""", unsafe_allow_html=True)

# =====================================================
# KEY PERFORMANCE INDICATORS (KPI CARDS)
# =====================================================

st.markdown('<div class="section-header">📈 Key Performance Indicators</div>', unsafe_allow_html=True)

# Calculate national KPIs
total_districts = len(df)
fully_covered = len(df[df['coverage_pct'] >= 100])
zero_coverage = len(df[df['coverage_pct'] < 1])
priority_districts = len(df[df['priority_flag'] == True])
avg_coverage = df['coverage_pct'].mean()

# Percentages for context
fully_covered_pct = (fully_covered / total_districts) * 100
zero_coverage_pct = (zero_coverage / total_districts) * 100
priority_pct = (priority_districts / total_districts) * 100

# Create 5 columns for KPIs
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">📍</div>
            <div class="kpi-label">Total Districts</div>
            <div class="kpi-value">{total_districts}</div>
            <div class="kpi-delta delta-neutral">Analyzed nationwide</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">✅</div>
            <div class="kpi-label">Fully Covered</div>
            <div class="kpi-value">{fully_covered}</div>
            <div class="kpi-delta delta-positive">{fully_covered_pct:.1f}% districts ↑</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">🚨</div>
            <div class="kpi-label">Zero Coverage</div>
            <div class="kpi-value">{zero_coverage}</div>
            <div class="kpi-delta delta-negative">{zero_coverage_pct:.1f}% critical ↓</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">⚠️</div>
            <div class="kpi-label">Priority Districts</div>
            <div class="kpi-value">{priority_districts}</div>
            <div class="kpi-delta delta-negative">{priority_pct:.1f}% need intervention</div>
        </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">📊</div>
            <div class="kpi-label">Avg Coverage</div>
            <div class="kpi-value">{avg_coverage:.1f}%</div>
            <div class="kpi-delta delta-neutral">Capped at 100%</div>
        </div>
    """, unsafe_allow_html=True)

# =====================================================
# INTERACTIVE FILTERS
# =====================================================

st.markdown('<div class="section-header">🔍 Filters</div>', unsafe_allow_html=True)

st.markdown('<div class="filter-container">', unsafe_allow_html=True)

# Create 3 columns for filters
filter_col1, filter_col2, filter_col3 = st.columns(3)

with filter_col1:
    states = sorted(df['state'].unique())
    selected_state = st.selectbox("Select State", ["All States"] + states)

with filter_col2:
    risk_levels = ["All Risk Levels", "CRITICAL", "HIGH", "LOW"]
    selected_risk = st.selectbox("Risk Level", risk_levels)

with filter_col3:
    priority_options = ["All", "Priority Only", "Non-Priority"]
    selected_priority = st.selectbox("Priority", priority_options)

# Apply filters
filtered_df = df.copy()

if selected_state != "All States":
    filtered_df = filtered_df[filtered_df['state'] == selected_state]

if selected_risk != "All Risk Levels":
    filtered_df = filtered_df[filtered_df['risk_level'] == selected_risk]

if selected_priority == "Priority Only":
    filtered_df = filtered_df[filtered_df['priority_flag'] == True]
elif selected_priority == "Non-Priority":
    filtered_df = filtered_df[filtered_df['priority_flag'] == False]

# Display filter info
st.markdown(f"""
    <div class="filter-info">
        📌 Showing {len(filtered_df)} districts based on selected filters
    </div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# =====================================================
# INDIA MAP - MBU COVERAGE VISUALIZATION
# =====================================================

st.markdown('<div class="section-header">🗺️ India Map - MBU Coverage Visualization</div>', unsafe_allow_html=True)

if india_geo is not None:
    # Prepare map data
    map_df = filtered_df.copy()
    map_df['district_key'] = (
        map_df['state'].str.upper().str.strip() + " | " +
        map_df['district'].str.upper().str.strip()
    )
    
    # Create tabs for different map views
    tab1, tab2 = st.tabs(["📊 Coverage Choropleth", "🚨 Priority Districts Overlay"])
    
    with tab1:
        # Coverage Choropleth Map
        fig_choropleth = px.choropleth(
            map_df,
            geojson=india_geo,
            locations="district_key",
            featureidkey="properties.district_key",
            color="coverage_pct",
            color_continuous_scale=["#d62728", "#ff7f0e", "#ffff00", "#7fbf7b", "#2ca02c"],
            range_color=[0, 100],
            hover_name="district",
            hover_data={
                "state": True,
                "district": False,
                "coverage_pct": ":.1f",
                "backlog_estimate": ":,.0f",
                "risk_level": True,
                "district_key": False
            },
            labels={
                "coverage_pct": "Coverage %",
                "backlog_estimate": "Backlog",
                "risk_level": "Risk Level",
                "state": "State"
            }
        )
        
        fig_choropleth.update_geos(
            visible=True,
            resolution=50,
            scope="asia",
            showcountries=True,
            countrycolor="black",
            showcoastlines=True,
            coastlinecolor="RebeccaPurple",
            projection_type="mercator",
            center={"lat": 20.5937, "lon": 78.9629},
            lataxis_range=[5, 38],
            lonaxis_range=[68, 98]
        )
        
        fig_choropleth.update_layout(
            height=600,
            margin={"r":0,"t":0,"l":0,"b":0},
            coloraxis_colorbar=dict(
                title="Coverage %",
                ticksuffix="%",
                thickness=15,
                len=0.7
            ),
            geo=dict(
                bgcolor='rgba(0,0,0,0)',
                lakecolor='lightblue',
            )
        )
        
        st.plotly_chart(fig_choropleth, use_container_width=True)
    
    with tab2:
        # Priority Districts Only - Choropleth by Risk Level
        priority_map_df = map_df[map_df['priority_flag'] == True].copy()
        
        if len(priority_map_df) > 0:
            # Create priority-only choropleth colored by risk level
            fig_priority = px.choropleth(
                priority_map_df,
                geojson=india_geo,
                locations="district_key",
                featureidkey="properties.district_key",
                color="risk_level",
                color_discrete_map={
                    "CRITICAL": "#d62728",
                    "HIGH": "#ff7f0e",
                    "LOW": "#2ca02c"
                },
                hover_name="district",
                hover_data={
                    "state": True,
                    "district": False,
                    "backlog_estimate": ":,.0f",
                    "coverage_pct": ":.1f",
                    "risk_level": True,
                    "district_key": False
                },
                labels={
                    "backlog_estimate": "Backlog",
                    "coverage_pct": "Coverage %",
                    "risk_level": "Risk Level",
                    "state": "State"
                },
                category_orders={"risk_level": ["CRITICAL", "HIGH", "LOW"]}
            )
            
            fig_priority.update_geos(
                visible=True,
                resolution=50,
                scope="asia",
                showcountries=True,
                countrycolor="black",
                showcoastlines=True,
                coastlinecolor="RebeccaPurple",
                projection_type="mercator",
                center={"lat": 20.5937, "lon": 78.9629},
                lataxis_range=[5, 38],
                lonaxis_range=[68, 98]
            )
            
            fig_priority.update_layout(
                height=600,
                margin={"r":0,"t":0,"l":0,"b":0},
                legend=dict(
                    title_text="Risk Level",
                    orientation="v",
                    yanchor="top",
                    y=0.99,
                    xanchor="left",
                    x=0.01
                ),
                geo=dict(
                    bgcolor='rgba(0,0,0,0)',
                    lakecolor='lightblue',
                )
            )
            
            st.plotly_chart(fig_priority, use_container_width=True)
            
            # Priority metrics below map
            metric_col1, metric_col2, metric_col3 = st.columns(3)
            
            critical_count = len(priority_map_df[priority_map_df['risk_level'] == 'CRITICAL'])
            total_priority_backlog = priority_map_df['backlog_estimate'].sum()
            avg_priority_coverage = priority_map_df['coverage_pct'].mean()
            
            with metric_col1:
                st.markdown(f"""
                    <div class="map-metric">
                        <div style="font-size: 1.5rem;">🔴</div>
                        <div class="map-metric-value">{critical_count}</div>
                        <div class="map-metric-label">Critical Districts</div>
                    </div>
                """, unsafe_allow_html=True)
            
            with metric_col2:
                st.markdown(f"""
                    <div class="map-metric">
                        <div style="font-size: 1.5rem;">📊</div>
                        <div class="map-metric-value">{total_priority_backlog:,.0f}</div>
                        <div class="map-metric-label">Total Priority Backlog</div>
                    </div>
                """, unsafe_allow_html=True)
            
            with metric_col3:
                st.markdown(f"""
                    <div class="map-metric">
                        <div style="font-size: 1.5rem;">📉</div>
                        <div class="map-metric-value">{avg_priority_coverage:.1f}%</div>
                        <div class="map-metric-label">Avg Coverage (Priority)</div>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No priority districts to display with current filters.")
    
    # Map Interpretation Guide (Expandable)
    with st.expander("ℹ️ Map Interpretation Guide"):
        st.markdown("""
        ### How to Read the Maps
        
        **Coverage Choropleth (Tab 1):**
        - **Red Districts (0-30%)**: Critical intervention needed
        - **Yellow Districts (30-70%)**: Moderate coverage, monitoring required
        - **Green Districts (70-100%)**: Good coverage, maintain efforts
        - **Hover** over any district to see detailed statistics
        
        **Priority Districts Overlay (Tab 2):**
        - Shows **only the 39 priority districts** requiring immediate action
        - **Color Coding**: Red = CRITICAL, Orange = HIGH, Green = LOW risk
        - Hover over districts to see backlog and coverage details
        - Non-priority districts are not displayed (map shows only intervention areas)
        
        **Key Insights:**
        - Geographic clusters indicate regional patterns needing coordinated response
        - Red districts = highest priority for biometric camps and immediate action
        - Mix of colors in a region = varied intervention strategies needed
        """)

else:
    st.warning("🗺️ Map visualization unavailable. India districts GeoJSON not found.")
    st.info("💡 Tip: Run the GeoJSON setup script to enable map visualizations.")

# =====================================================
# STATISTICAL VISUALIZATIONS
# =====================================================

st.markdown('<div class="section-header">📊 Statistical Analysis</div>', unsafe_allow_html=True)

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    # Coverage Distribution Histogram
    fig_hist = px.histogram(
        filtered_df,
        x="coverage_pct",
        nbins=20,
        title="District Coverage Distribution (Capped at 100%)",
        labels={"coverage_pct": "Coverage Percentage", "count": "Number of Districts"},
        color_discrete_sequence=["#1f77b4"]
    )
    
    fig_hist.update_layout(
        height=400,
        showlegend=False,
        xaxis_title="Coverage %",
        yaxis_title="Number of Districts"
    )
    
    st.plotly_chart(fig_hist, use_container_width=True)

with chart_col2:
    # Risk Level Breakdown
    risk_counts = filtered_df['risk_level'].value_counts().reset_index()
    risk_counts.columns = ['Risk Level', 'Count']
    
    fig_risk = px.bar(
        risk_counts,
        x="Risk Level",
        y="Count",
        title="District Risk Classification",
        color="Risk Level",
        color_discrete_map={
            "CRITICAL": "#d62728",
            "HIGH": "#ff7f0e",
            "LOW": "#2ca02c"
        },
        text="Count"
    )
    
    fig_risk.update_layout(
        height=400,
        showlegend=False,
        xaxis_title="Risk Level",
        yaxis_title="Number of Districts"
    )
    
    fig_risk.update_traces(textposition='outside')
    
    st.plotly_chart(fig_risk, use_container_width=True)

# =====================================================
# TOP 10 DISTRICTS BY BACKLOG
# =====================================================

st.markdown('<div class="section-header">🔴 Top 10 Districts by Backlog</div>', unsafe_allow_html=True)

top10_df = filtered_df.nlargest(10, 'backlog_estimate').copy()
top10_df['district_label'] = top10_df['state'] + ' - ' + top10_df['district']

fig_top10 = px.bar(
    top10_df,
    y="district_label",
    x="backlog_estimate",
    orientation='h',
    title="Top 10 Districts with Highest MBU Backlog",
    color="risk_level",
    color_discrete_map={
        "CRITICAL": "#d62728",
        "HIGH": "#ff7f0e",
        "LOW": "#2ca02c"
    },
    labels={
        "backlog_estimate": "Backlog (MBU Pending)",
        "district_label": "District"
    },
    text="backlog_estimate"
)

fig_top10.update_layout(
    height=400,
    showlegend=True,
    legend_title_text="Risk Level"
)

fig_top10.update_traces(texttemplate='%{text:,.0f}', textposition='outside')
fig_top10.update_yaxes(autorange="reversed")

st.plotly_chart(fig_top10, use_container_width=True)

# =====================================================
# PRIORITY DISTRICTS TABLE
# =====================================================

st.markdown('<div class="section-header">🚨 High Priority Districts (Requires Immediate Action)</div>', unsafe_allow_html=True)

priority_df = filtered_df[filtered_df['priority_flag'] == True].copy()

if len(priority_df) > 0:
    # Sort by backlog
    priority_df = priority_df.sort_values('backlog_estimate', ascending=False)
    
    # Select columns for display
    display_priority_df = priority_df[[
        'state', 'district', 'total_enrolments', 
        'total_biometric_updates', 'backlog_estimate', 
        'coverage_pct', 'risk_level'
    ]].copy()
    
    display_priority_df.columns = [
        'State', 'District', 'Enrolments', 
        'Biometric Updates', 'Backlog', 
        'Coverage %', 'Risk Level'
    ]
    
    # Function to style risk level cells
    def style_risk_level(row):
        if row['Risk Level'] == 'CRITICAL':
            return ['', '', '', '', '', '', 'background-color: #ffcccc; color: #d32f2f; font-weight: bold']
        elif row['Risk Level'] == 'HIGH':
            return ['', '', '', '', '', '', 'background-color: #ffe6cc; color: #f57c00; font-weight: bold']
        elif row['Risk Level'] == 'LOW':
            return ['', '', '', '', '', '', 'background-color: #ccffcc; color: #2e7d32; font-weight: bold']
        return [''] * 7
    
    # Display styled table
    st.dataframe(
        display_priority_df.style.format({
            'Enrolments': '{:,.0f}',
            'Biometric Updates': '{:,.0f}',
            'Backlog': '{:,.0f}',
            'Coverage %': '{:.1f}%'
        }).apply(style_risk_level, axis=1),
        use_container_width=True,
        height=400
    )
    
    # Download button
    csv = priority_df.to_csv(index=False)
    st.download_button(
        label="📥 Download Priority Districts CSV",
        data=csv,
        file_name="priority_districts.csv",
        mime="text/csv"
    )
else:
    st.markdown("""
        <div class="success-box">
            ✅ No priority districts found in current filters!
        </div>
    """, unsafe_allow_html=True)

# =====================================================
# ALL DISTRICTS TABLE (EXPANDABLE)
# =====================================================

with st.expander("📋 View All Filtered Districts"):
    all_display_df = filtered_df.sort_values('backlog_estimate', ascending=False)
    
    st.dataframe(
        all_display_df.style.format({
            'total_enrolments': '{:,.0f}',
            'total_biometric_updates': '{:,.0f}',
            'backlog_estimate': '{:,.0f}',
            'coverage_pct': '{:.1f}%'
        }),
        use_container_width=True,
        height=400
    )

# =====================================================
# METHODOLOGY NOTES & TRANSPARENCY
# =====================================================

with st.expander("ℹ️ Methodology Notes & Transparency"):
    st.markdown("""
    ### Methodology
    
    **Model Type:** Operational Proxy Model (2025 Enrolment vs Compliance)
    
    **Data Sources:**
    - **Enrolment data**: UIDAI Aadhaar enrolment records (2025) – 1,006,029 total records
    - **Biometric data**: UIDAI biometric update records (2025) – 1,861,108 total records
    - **Geographic**: District-level aggregation across 750 districts (after noise filtering)
    
    **Key Definitions:**
    - **Coverage %**: Calculated as (Actual Biometric Updates / Expected Updates from Enrolments) × 100
    - **Coverage is capped at 100%** for policy interpretation purposes
    - **Backlog**: Expected updates minus actual updates (pending MBU count)
    - **Enrolments Proxy**: District-level enrolment count used as population proxy
    
    ---
    
    ### Risk Levels
    
    - 🔴 **CRITICAL**: Coverage < 10% (immediate intervention required)
    - 🟠 **HIGH**: Coverage 10-30% (active monitoring and planning needed)
    - 🟢 **LOW**: Coverage ≥ 30% (routine monitoring sufficient)
    
    ---
    
    ### Priority Flag Logic
    
    A district is flagged as **PRIORITY** if any of the following conditions are met:
    1. Risk Level is **CRITICAL** (coverage < 10%), **OR**
    2. Risk Level is **HIGH** (coverage 10-30%), **OR**
    3. Absolute backlog exceeds **5,000 children**
    
    ---
    
    ### Important Notes
    
    - This is a **proxy model** based on enrolment patterns, not direct cohort tracking
    - Coverage values > 100% indicate strong compliance (can happen when actual updates exceed baseline enrolments)
    - For policy purposes, coverage is **capped at 100%** to focus on deficit areas
    - No historical cohort aging data available; model uses 2025 snapshot only
    
    ---
    
    ### Data Quality
    
    - **Districts Analyzed**: 750 (after removing records with missing/invalid district names)
    - **Map Match Rate**: ~68% (510 districts matched to GeoJSON boundaries out of 750)
    - **Name Mismatches**: 240 districts couldn't be mapped due to spelling variations
    - **Filtering**: Records with enrolments < 10 removed as noise
    
    ---
    
    ### Limitations
    
    - No historical cohort data available (cannot track age-specific populations)
    - Uses enrolment-derived population proxy (may not reflect true eligible population)
    - Coverage capped at 100% masks over-performance in some districts
    - Map visualization limited by district name matching accuracy
    - Does not account for migration, deaths, or population changes post-enrolment
    
    ---
    
    ### Contact Information
    
    **Project**: Drishti – Aadhaar MBU Coverage Monitoring  
    **Purpose**: Operational planning and resource allocation for biometric update campaigns  
    **Last Updated**: January 15, 2026  
    **Data Vintage**: 2025 Enrolment and Biometric Records
    
    For questions or clarifications, contact the Project Drishti Team.
    """)

# =====================================================
# FOOTER
# =====================================================

st.markdown("""
    <div class="dashboard-footer">
        <div style="font-size: 1.2rem; font-weight: bold; margin-bottom: 0.5rem;">
            Project Drishti – Aadhaar MBU Coverage Monitoring System
        </div>
        <div>
            Built with Streamlit | Data as of 2025 | Operational Proxy Model
        </div>
    </div>
""", unsafe_allow_html=True)
