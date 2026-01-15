# PROJECT DRISHTI - Comprehensive Documentation

## PROJECT OVERVIEW

**Project Name**: Project Drishti  
**Purpose**: UIDAI Aadhar Data Analysis Dashboard  
**Core Feature**: Mandatory Biometric Update (MBU) Backlog Tracking  
**Technology Stack**: Python, Pandas, Streamlit, Plotly, Folium  
**Data Year**: 2025  
**Status**: Analysis Complete, Dashboard Pending  

---

## PROJECT STRUCTURE

```
project_drishti/
│
├── data/
│   ├── api_data_aadhar_enrolment/
│   │   ├── api_data_aadhar_enrolment_0_500000.csv (500,000 rows)
│   │   ├── api_data_aadhar_enrolment_500000_1000000.csv (500,000 rows)
│   │   └── api_data_aadhar_enrolment_1000000_1006029.csv (6,029 rows)
│   │   TOTAL: 1,006,029 rows
│   │
│   ├── api_data_aadhar_demographic/
│   │   ├── api_data_aadhar_demographic_0_500000.csv (500,000 rows)
│   │   ├── api_data_aadhar_demographic_500000_1000000.csv (500,000 rows)
│   │   ├── api_data_aadhar_demographic_1000000_1500000.csv (500,000 rows)
│   │   ├── api_data_aadhar_demographic_1500000_2000000.csv (500,000 rows)
│   │   └── api_data_aadhar_demographic_2000000_2071700.csv (71,700 rows)
│   │   TOTAL: 2,071,700 rows
│   │
│   └── api_data_aadhar_biometric/
│       ├── api_data_aadhar_biometric_0_500000.csv (500,000 rows)
│       ├── api_data_aadhar_biometric_500000_1000000.csv (500,000 rows)
│       ├── api_data_aadhar_biometric_1000000_1500000.csv (500,000 rows)
│       └── api_data_aadhar_biometric_1500000_1861108.csv (361,108 rows)
│       TOTAL: 1,861,108 rows
│
├── analysis.py (Main analysis script - 159 lines)
├── app.py (Streamlit dashboard - NOT YET IMPLEMENTED)
├── check_years.py (Diagnostic utility)
└── requirements.txt (Dependencies)
```

---

## DATA STRUCTURE & SCHEMAS

### 1. ENROLMENT DATA (1,006,029 rows × 9 columns)

**Original Columns (7):**
- `date` - Enrolment date (converted to datetime)
- `state` - State name (normalized to UPPERCASE)
- `district` - District name (normalized to UPPERCASE)
- `pincode` - 6-digit postal code (zero-padded)
- `age_0_5` - Number of children aged 0-5 enrolled
- `age_5_17` - Number of children aged 5-17 enrolled
- `age_18_greater` - Number of adults 18+ enrolled

**Added Columns (2):**
- `year` - Extracted from date (2025.0)
- `month` - Extracted from date (1-12)

**Data Characteristics:**
- All data from year 2025
- Covers 1,009 unique districts
- Age groups track enrolment by demographic

---

### 2. DEMOGRAPHIC DATA (2,071,700 rows × 8 columns)

**Original Columns (6):**
- `date` - Record date (converted to datetime)
- `state` - State name (normalized to UPPERCASE)
- `district` - District name (normalized to UPPERCASE)
- `pincode` - 6-digit postal code (zero-padded)
- `demo_age_5_17` - Demographic count for age 5-17
- `demo_age_17_` - Demographic count for age 17+

**Added Columns (2):**
- `year` - Extracted from date (2025.0)
- `month` - Extracted from date (1-12)

**Data Characteristics:**
- Largest dataset (2M+ rows)
- Demographic information by location
- Age-based segmentation

---

### 3. BIOMETRIC DATA (1,861,108 rows × 8 columns)

**Original Columns (6):**
- `date` - Biometric update date (converted to datetime)
- `state` - State name (normalized to UPPERCASE)
- `district` - District name (normalized to UPPERCASE)
- `pincode` - 6-digit postal code (zero-padded)
- `bio_age_5_17` - Biometric updates for age 5-17
- `bio_age_17_` - Biometric updates for age 17+

**Added Columns (2):**
- `year` - Extracted from date (2025.0)
- `month` - Extracted from date (1-12)

**Data Characteristics:**
- 1.86M biometric update records
- Covers 1,037 unique districts
- Critical for MBU backlog calculation

---

## IMPLEMENTED FEATURES

### FEATURE 1: Multi-File Data Loading

**Function:** `load_csv_from_folder(folder_path)`

**Purpose:** Load and combine multiple CSV files from a directory into a single pandas DataFrame

**Implementation:**
```python
- Uses glob to find all CSV files in directory
- Loads each file into a DataFrame
- Combines using pd.concat() with ignore_index=True
- Provides progress feedback for each file
- Error handling for corrupted files
```

**Benefits:**
- Handles large datasets split across multiple files
- Memory efficient loading
- Progress tracking
- Robust error handling

---

### FEATURE 2: Data Standardization

**Purpose:** Clean and normalize data for consistent analysis

**Standardization Steps:**

1. **State Names:**
   - Converted to UPPERCASE
   - Whitespace trimmed
   - Example: "Delhi" → "DELHI"

2. **District Names:**
   - Converted to UPPERCASE
   - Whitespace trimmed
   - Example: "south delhi" → "SOUTH DELHI"

3. **Pincodes:**
   - Converted to string
   - Zero-padded to 6 digits
   - Example: "1234" → "001234"

4. **Dates:**
   - Converted to datetime objects
   - Invalid dates handled with errors='coerce'
   - Example: "2025-01-15" → datetime(2025, 1, 15)

**Why This Matters:**
- Prevents duplicate districts ("Delhi" vs "DELHI" vs "delhi ")
- Ensures consistent pincode format
- Enables time-based analysis
- Fixes data quality issues

---

### FEATURE 3: Time-Based Feature Extraction

**Purpose:** Enable temporal analysis and trend tracking

**Extracted Features:**
- `year` - Four-digit year (2025)
- `month` - Month number (1-12)

**Use Cases:**
- Year-over-year comparisons
- Monthly trend analysis
- Seasonal pattern detection
- Cohort analysis

---

## CORE FEATURE: MBU BACKLOG CALCULATION

### CONCEPT

**MBU (Mandatory Biometric Update) Backlog** identifies districts where children aged 5-17 have NOT completed required biometric updates.

**The Problem:**
- Children enrolled in Aadhar when young (age 0-5)
- After age 5, biometric data changes (fingerprints, iris)
- UIDAI requires updates every few years
- Many children don't return for updates → BACKLOG

**Business Impact:**
- UIDAI loses track of citizens
- Invalid biometric data
- Security concerns
- Policy compliance issues

---

### MBU CALCULATION METHODOLOGY

#### STEP 1: Identify Current Year
```python
CURRENT_YEAR = enrol['year'].max()  # 2025.0
```

#### STEP 2: Calculate EXPECTED MBU Demand
```python
expected_mbu = (
    enrol[enrol['year'] == CURRENT_YEAR]
    .groupby(['state', 'district'])
    ['age_5_17']  # Children who need updates
    .sum()
    .reset_index(name='expected_mbu')
)
```

**Logic:** 
- Take all children aged 5-17 in enrolment data
- Group by state and district
- Sum expected updates per district
- Result: 1,009 districts tracked

#### STEP 3: Calculate ACTUAL Biometric Updates
```python
actual_mbu = (
    bio
    .groupby(['state', 'district'])
    ['bio_age_5_17']  # Actual updates recorded
    .sum()
    .reset_index(name='actual_mbu')
)
```

**Logic:**
- Take all biometric updates for age 5-17
- Group by state and district
- Sum actual updates per district
- Result: 1,037 districts with updates

#### STEP 4: Merge and Compute BACKLOG
```python
mbu_gap = expected_mbu.merge(
    actual_mbu,
    on=['state', 'district'],
    how='left'
)

mbu_gap['actual_mbu'] = mbu_gap['actual_mbu'].fillna(0)
mbu_gap['pending_mbu'] = mbu_gap['expected_mbu'] - mbu_gap['actual_mbu']
mbu_gap.loc[mbu_gap['pending_mbu'] < 0, 'pending_mbu'] = 0
```

**Logic:**
- Merge expected with actual on state+district
- Fill missing actual updates with 0
- Calculate: PENDING = EXPECTED - ACTUAL
- Ensure no negative backlog
- Sort by highest backlog first

---

## ANALYSIS RESULTS

### TOP 10 MBU BACKLOG DISTRICTS

| Rank | State | District | Expected | Actual | **BACKLOG** | Coverage |
|------|-------|----------|----------|--------|-------------|----------|
| 1 | BIHAR | PASHCHIM CHAMPARAN | 10,622 | 40 | **10,582** | 0.4% |
| 2 | BIHAR | PURBI CHAMPARAN | 9,950 | 0 | **9,950** | 0.0% |
| 3 | KARNATAKA | BENGALURU URBAN | 7,055 | 0 | **7,055** | 0.0% |
| 4 | GUJARAT | BANAS KANTHA | 6,470 | 59 | **6,411** | 0.9% |
| 5 | WEST BENGAL | DINAJPUR UTTAR | 4,859 | 0 | **4,859** | 0.0% |
| 6 | GUJARAT | DOHAD | 6,922 | 2,168 | **4,754** | 31.3% |
| 7 | MEGHALAYA | EAST KHASI HILLS | 13,209 | 8,982 | **4,227** | 68.0% |
| 8 | MEGHALAYA | WEST KHASI HILLS | 7,467 | 3,326 | **4,141** | 44.5% |
| 9 | UTTAR PRADESH | SIDDHARTH NAGAR | 2,586 | 0 | **2,586** | 0.0% |
| 10 | WEST BENGAL | 24 PARAGANAS NORTH | 2,458 | 0 | **2,458** | 0.0% |

### KEY INSIGHTS

**Critical Observations:**

1. **Bihar Crisis:** 
   - Top 2 districts both in Bihar
   - Combined backlog: 20,532 children
   - Near-zero compliance (0-0.4%)

2. **Zero Compliance Districts:**
   - Bengaluru Urban: 7,055 pending (0% coverage)
   - Purbi Champaran: 9,950 pending (0% coverage)
   - 5 of top 10 have ZERO updates

3. **Partial Success:**
   - Meghalaya districts show 44-68% coverage
   - Gujarat Dohad: 31.3% coverage
   - Still significant gaps

4. **Geographic Patterns:**
   - Bihar: Systematic failure
   - Karnataka: Urban center issues
   - West Bengal: Multiple districts affected

---

## DATASET STATISTICS

### Data Volume Summary

| Dataset | Rows | Columns | Size | Districts |
|---------|------|---------|------|-----------|
| Enrolment | 1,006,029 | 9 | ~46 MB | 1,009 |
| Demographic | 2,071,700 | 8 | ~91 MB | - |
| Biometric | 1,861,108 | 8 | ~82 MB | 1,037 |
| **TOTAL** | **4,938,837** | - | **~219 MB** | - |

### Processing Stats

- **Files Loaded:** 12 CSV files
- **Loading Time:** ~5-10 seconds
- **Memory Usage:** ~500 MB (in-memory DataFrames)
- **MBU Calculations:** 1,009 districts processed

---

## TECHNICAL IMPLEMENTATION

### Python Libraries Used

1. **pandas** (2.3.1)
   - Data loading and manipulation
   - DataFrame operations
   - Groupby aggregations

2. **numpy** (2.3.2)
   - Numerical operations
   - Array handling

3. **glob** (built-in)
   - File pattern matching
   - CSV discovery

4. **os** (built-in)
   - Path operations
   - File system navigation

### Data Processing Pipeline

```
1. LOAD DATA
   ↓ glob.glob() finds CSV files
   ↓ pd.read_csv() loads each file
   ↓ pd.concat() combines DataFrames
   
2. STANDARDIZE
   ↓ str.upper().strip() normalizes text
   ↓ str.zfill(6) standardizes pincodes
   ↓ pd.to_datetime() converts dates
   
3. EXTRACT FEATURES
   ↓ dt.year extracts year
   ↓ dt.month extracts month
   
4. CALCULATE MBU
   ↓ Filter by year
   ↓ groupby(['state', 'district'])
   ↓ sum() aggregates counts
   ↓ merge() combines expected/actual
   ↓ Calculate backlog
   
5. RESULTS
   ↓ sort_values() ranks districts
   ↓ Print top 10 backlog districts
```

---

## CODE STRUCTURE

### analysis.py (159 lines)

**Section 1: Imports (Lines 1-3)**
```python
import pandas as pd
import glob
import os
```

**Section 2: Data Loading Function (Lines 5-30)**
- `load_csv_from_folder()` - Loads and combines CSVs

**Section 3: Load Datasets (Lines 32-39)**
- Loads enrolment, demographic, biometric data

**Section 4: Standardization (Lines 41-65)**
- Normalizes state, district, pincode
- Converts dates
- Extracts year, month

**Section 5: MBU Backlog Calculation (Lines 67-136)**
- Calculates expected vs actual updates
- Computes backlog
- Prints top 10 districts

**Section 6: Summary (Lines 138-159)**
- Prints dataset summary
- Shows column names

---

## WHAT HAS BEEN ACCOMPLISHED

### ✅ COMPLETED

1. **Project Setup**
   - Directory structure created
   - Dependencies installed
   - Data organized

2. **Data Loading**
   - Multi-file CSV loader implemented
   - 12 files successfully combined
   - 4.9M+ rows loaded

3. **Data Cleaning**
   - State/district normalization
   - Pincode standardization
   - Date parsing

4. **Feature Engineering**
   - Year/month extraction
   - Time-based features

5. **Core Analysis**
   - MBU backlog calculation
   - District-level aggregation
   - Priority ranking

6. **Results Generated**
   - Top 10 backlog districts identified
   - Coverage rates calculated
   - Insights documented

### ⏳ PENDING

1. **Streamlit Dashboard (app.py)**
   - NOT YET IMPLEMENTED
   - Will create interactive visualizations
   - Maps, charts, filters

2. **Additional Analysis**
   - State-level summaries
   - Time trends
   - Pincode analysis

3. **Visualizations**
   - Choropleth maps
   - Bar charts
   - Trend lines

---

## DEPENDENCIES (requirements.txt)

```
pandas==2.3.1
numpy==2.3.2
streamlit==1.53.0
plotly==6.5.2
folium==0.20.0
streamlit-folium==0.26.1
```

**Installation:**
```bash
pip install pandas numpy streamlit plotly folium streamlit-folium
```

---

## USAGE

### Running the Analysis

```bash
cd project_drishti
python analysis.py
```

### Expected Output

```
============================================================
LOADING AADHAR DATA
============================================================
>> Loading 3 files from data/api_data_aadhar_enrolment...
  + Loaded api_data_aadhar_enrolment_0_500000.csv - 500,000 rows
  + Loaded api_data_aadhar_enrolment_500000_1000000.csv - 500,000 rows
  + Loaded api_data_aadhar_enrolment_1000000_1006029.csv - 6,029 rows
OK: Combined total: 1,006,029 rows

[... data loading continues ...]

============================================================
TOP 10 MBU BACKLOG DISTRICTS
============================================================
        STATE           DISTRICT  EXPECTED  ACTUAL  PENDING
        BIHAR PASHCHIM CHAMPARAN     10622      40   10582.0
        BIHAR    PURBI CHAMPARAN      9950       0    9950.0
[... results continue ...]
```

---

## KEY METRICS

### Data Quality
- **Missing Districts:** Some districts in biometric data not in enrolment
- **Date Coverage:** All data from 2025
- **Completeness:** No NULL values after standardization

### Performance
- **Load Time:** ~5-10 seconds
- **Processing Time:** ~2-3 seconds
- **Total Runtime:** <15 seconds

### Scalability
- Handles 5M+ rows efficiently
- Memory usage ~500 MB
- Can scale to 10M+ rows with same architecture

---

## NEXT STEPS

1. **Build Streamlit Dashboard**
   - Interactive UI
   - Data filters
   - Visual charts

2. **Add Maps**
   - Folium integration
   - Choropleth maps
   - District-level heat maps

3. **Enhance Analysis**
   - Trend analysis
   - Predictive modeling
   - Anomaly detection

4. **Export Capabilities**
   - CSV export
   - PDF reports
   - Excel dashboards

---

## CONCLUSION

Project Drishti successfully analyzes 4.9M+ Aadhar records to identify critical gaps in mandatory biometric updates. The MBU backlog calculation reveals:

- **20,532 children** in Bihar alone need updates
- **Multiple districts** with 0% compliance
- **Clear priorities** for UIDAI intervention

The analysis is complete and ready for dashboard visualization.

---

**Last Updated:** 2026-01-15  
**Status:** Analysis Complete, Dashboard Pending  
**Total Lines of Code:** 159 (analysis.py)  
**Total Data Rows:** 4,938,837  
**Districts Analyzed:** 1,009  
