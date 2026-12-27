<div align="center">

# Project Drishti

**A district-level analytics dashboard for exploring Aadhaar biometric-update coverage proxies.**

![Python: Streamlit](https://img.shields.io/badge/Python-Streamlit-ff4b4b?style=flat-square&logo=streamlit&logoColor=white) ![Visualization: Plotly](https://img.shields.io/badge/Visualization-Plotly-3f4f75?style=flat-square&logo=plotly&logoColor=white) ![Districts: 750 analyzed](https://img.shields.io/badge/Districts-750%20analyzed-2563eb?style=flat-square) ![Data: 2025 proxy model](https://img.shields.io/badge/Data-2025%20proxy%20model-64748b?style=flat-square)

[Dashboard](#-dashboard-features) · [Methodology](#-data--methodology) · [Quick start](#-quick-start)

</div>

> [!IMPORTANT]
> Educational analytics prototype. Its coverage indicator is an enrolment-derived proxy, not verified individual-level MBU coverage or an official UIDAI assessment. Geographic matching and cohort limitations apply.

| Documented metric | Figure |
|---|---:|
| Districts included | 750 |
| Districts flagged as priority | 39 |
| GeoJSON matches | ~68% |

![Dashboard Preview](docs/images/dashboard_preview.png)

---

## 📊 Overview

Project Drishti is a comprehensive monitoring system designed to track and visualize Aadhaar Mandatory Biometric Update (MBU) coverage across 750 districts in India. The dashboard provides policy makers and field operations teams with actionable insights to identify priority areas requiring intervention.

### Key Features

- **📈 Five Comprehensive KPIs** - Track total districts, coverage rates, zero-coverage areas, and priority interventions
- **🗺️ Interactive India Map** - Dual visualization system (choropleth + priority overlay) with district-level granularity
- **🔍 Advanced Filtering** - Filter by state, risk level, and priority status with instant updates
- **📊 Statistical Analysis** - Coverage distribution histograms and risk breakdown charts
- **🎯 Priority Districts Table** - Styled, sortable table with downloadable CSV reports
- **📱 Responsive Design** - Works seamlessly on desktop, tablet, and mobile devices
- **🎨 Professional UI** - Modern card-based design with smooth animations and color-coded risk levels

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Kshitij2011-spec/Project-Drishti.git
   cd Project-Drishti
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the analysis** (first time only)
   ```bash
   python analysis.py
   ```
   This generates `outputs/district_metrics.csv` with calculated metrics.

4. **Launch the dashboard**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   - The dashboard will automatically open at `http://localhost:8501`
   - If not, navigate to the URL shown in the terminal

---

## 📁 Project Structure

```
project_drishti/
│
├── app.py                          # Main dashboard application
├── analysis.py                     # Data processing and metric calculation
├── requirements.txt                # Python dependencies
│
├── data/
│   └── india_districts.geojson     # Geographic boundary data for maps
│
├── outputs/
│   └── district_metrics.csv        # Generated metrics file
│
├── docs/
│   ├── DASHBOARD_VISUAL_GUIDE.md   # Complete dashboard documentation
│   ├── PROJECT_SUMMARY.md          # Project overview and background
│   ├── PROJECT_DOCUMENTATION.md    # Technical documentation
│   ├── MBU_CORRECTION_METHODOLOGY.md  # Methodology explanation
│   ├── FINAL_AUDIT_REPORT.md       # Data quality audit
│   └── GEOJSON_SETUP.md           # Map setup instructions
│
└── scripts/
    ├── download_geojson.py         # GeoJSON download utility
    ├── convert_shapefile.py        # Shapefile conversion tool
    ├── check_map_matching.py       # Map matching verification
    └── check_years.py              # Data year validation
```

---

## 🎯 Dashboard Features

### 1. Key Performance Indicators (KPIs)

<img src="docs/images/kpi_cards.png" alt="KPI Cards" width="800"/>

Five comprehensive metrics provide an at-a-glance overview:
- **Total Districts**: 750 districts analyzed nationwide
- **Fully Covered**: 702 districts with 100% coverage (93.6%)
- **Zero Coverage**: 24 districts requiring immediate attention (3.2%)
- **Priority Districts**: 39 districts flagged for intervention
- **Average Coverage**: 94.6% (capped at 100%)

### 2. Interactive Map Visualizations

#### Coverage Choropleth
- Color-coded map showing coverage percentage per district
- Red (0%) → Yellow (50%) → Green (100%) gradient
- Interactive hover tooltips with detailed statistics

#### Priority Districts Overlay
- Bubble map showing only the 39 priority districts
- Bubble size proportional to backlog
- Color-coded by risk level (CRITICAL/HIGH/LOW)

### 3. Advanced Filtering System

Filter data by:
- **State**: Select from 33 states or view all India
- **Risk Level**: CRITICAL (<10%), HIGH (10-30%), LOW (≥30%)
- **Priority Status**: Priority only, Non-priority, or All

All visualizations update instantly with filter changes.

### 4. Statistical Analysis

- **Coverage Distribution Histogram**: Shows district spread across coverage percentages
- **Risk Level Breakdown**: Bar chart displaying district counts per risk category
- **Top 10 Backlog Districts**: Horizontal bar chart identifying highest-backlog areas

### 5. Priority Districts Table

Styled, interactive table with:
- 7 key columns (State, District, Enrolments, Biometric Updates, Backlog, Coverage %, Risk Level)
- Color-coded risk level cells
- Formatted numbers with thousand separators
- Downloadable CSV export
- 400px scrollable view

---

## 📊 Data & Methodology

### Operational Proxy Model (2025)

This dashboard uses an operational proxy model based on:

**Data Sources:**
- **Enrolment Data**: UIDAI Aadhaar enrolment records (2025) - 1,006,029 records
- **Biometric Data**: UIDAI biometric update records (2025) - 1,861,108 records
- **Geographic Data**: District-level aggregation across 750 districts

**Key Metrics:**
- **Coverage %**: `(Actual Biometric Updates / Expected Updates from Enrolments) × 100`
- **Backlog**: `Expected Updates - Actual Updates`
- **Risk Level**: 
  - 🔴 CRITICAL: Coverage < 10%
  - 🟠 HIGH: Coverage 10-30%
  - 🟢 LOW: Coverage ≥ 30%

**Priority Flag Logic:**

A district is flagged as **PRIORITY** if:
1. Risk Level is CRITICAL (coverage < 10%), **OR**
2. Risk Level is HIGH (coverage 10-30%), **OR**
3. Absolute backlog exceeds 5,000 children

### Data Quality

- **Districts Analyzed**: 750 (after noise filtering)
- **Map Match Rate**: ~68% (510 districts matched to GeoJSON)
- **Coverage Capped**: Values >100% are capped for policy interpretation

### Limitations

- No historical cohort data available
- Uses enrolment-derived population proxy
- Coverage capping may mask over-performance
- Map visualization limited by district name matching accuracy
- Does not account for migration or population changes

For detailed methodology, see [MBU_CORRECTION_METHODOLOGY.md](docs/MBU_CORRECTION_METHODOLOGY.md).

---

## 🛠️ Technical Stack

| Component | Technology |
|-----------|-----------|
| **Frontend Framework** | Streamlit 1.29+ |
| **Data Processing** | Pandas, NumPy |
| **Visualizations** | Plotly Express |
| **Maps** | Plotly Choropleth & Scatter Geo |
| **Styling** | Custom CSS with Streamlit |
| **Python Version** | 3.8+ |

---

## 📦 Dependencies

```txt
streamlit>=1.29.0
pandas>=2.0.0
plotly>=5.17.0
numpy>=1.24.0
```

Install all dependencies with:
```bash
pip install -r requirements.txt
```

---

## 🗺️ Setting Up GeoJSON Maps

The dashboard requires India district GeoJSON data for map visualizations.

### Option 1: Download Pre-converted GeoJSON

```bash
python scripts/download_geojson.py
```

### Option 2: Convert from Shapefile

If you have district shapefiles:
```bash
python scripts/convert_shapefile.py
```

Place the resulting `india_districts.geojson` in the `data/` directory.

For detailed instructions, see [GEOJSON_SETUP.md](docs/GEOJSON_SETUP.md).

---

## 📖 Documentation

Comprehensive documentation is available in the `docs/` directory:

- **[DASHBOARD_VISUAL_GUIDE.md](docs/DASHBOARD_VISUAL_GUIDE.md)** - Complete visual and functional description of the dashboard interface
- **[PROJECT_SUMMARY.md](docs/PROJECT_SUMMARY.md)** - Project background, objectives, and outcomes
- **[PROJECT_DOCUMENTATION.md](docs/PROJECT_DOCUMENTATION.md)** - Technical architecture and implementation details
- **[MBU_CORRECTION_METHODOLOGY.md](docs/MBU_CORRECTION_METHODOLOGY.md)** - Detailed explanation of the proxy model and calculations
- **[FINAL_AUDIT_REPORT.md](docs/FINAL_AUDIT_REPORT.md)** - Data quality audit and validation results

---

## 🎨 Design Principles

The dashboard adheres to the following design principles:

1. **Visual Hierarchy** - Important metrics are larger and more prominent
2. **Consistent Styling** - Uniform color palette and spacing throughout
3. **Information Density** - Maximum insights per screen area
4. **Progressive Disclosure** - Details available on-demand via expandable sections
5. **Action-Oriented** - Clear priorities with download capabilities
6. **Transparency** - Full methodology always accessible
7. **Performance** - Fast load times with data caching
8. **Responsiveness** - Adapts to different screen sizes
9. **Accessibility** - Clear labels, good contrast, readable fonts
10. **Professional Aesthetics** - Modern design with depth and polish

---

## 🚀 Usage Examples

### Scenario 1: Identify Priority Districts in a Specific State

1. Open the dashboard
2. Select "BIHAR" from the State dropdown
3. Review updated KPIs showing 2 priority districts
4. Scroll to Priority Districts Table
5. Click "Download Priority Districts CSV" for offline reporting

### Scenario 2: View National Coverage Distribution

1. Keep all filters at default ("All States", "All Risk Levels", "All")
2. Scroll to "Statistical Analysis" section
3. Review Coverage Distribution Histogram showing peak at 100%
4. Check Risk Level Breakdown to see 712 LOW-risk districts

### Scenario 3: Focus on Critical Districts Only

1. Select "CRITICAL" from Risk Level dropdown
2. View 32 districts with <10% coverage
3. Examine Top 10 Backlog chart to identify worst performers
4. Use Priority Districts Table to plan intervention campaigns

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/YourFeature`)
3. Commit your changes (`git commit -m 'Add YourFeature'`)
4. Push to the branch (`git push origin feature/YourFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👥 Team

**Project Drishti Team**

For questions or support, please open an issue on GitHub.

---

## 🙏 Acknowledgments

- Data sourced from UIDAI Aadhaar enrolment and biometric update records
- District boundaries from India GeoJSON datasets
- Built with [Streamlit](https://streamlit.io/), [Plotly](https://plotly.com/), and [Pandas](https://pandas.pydata.org/)

---

## 📊 Dashboard Screenshot

![Full Dashboard](docs/images/full_dashboard.png)

---

**Last Updated**: January 15, 2026  
**Dashboard Version**: Enhanced v1.0  
**Data Vintage**: 2025 Enrolment and Biometric Records
