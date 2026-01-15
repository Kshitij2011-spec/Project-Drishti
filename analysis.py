import pandas as pd
import glob
import os

# Function to load and combine multiple CSV files from a directory
def load_csv_from_folder(folder_path):
    """Load all CSV files from a folder and combine them into one DataFrame"""
    csv_files = glob.glob(os.path.join(folder_path, "*.csv"))
    
    if not csv_files:
        print(f"WARNING: No CSV files found in {folder_path}")
        return None
    
    print(f">> Loading {len(csv_files)} files from {folder_path}...")
    dataframes = []
    
    for file in csv_files:
        try:
            df = pd.read_csv(file)
            dataframes.append(df)
            print(f"  + Loaded {os.path.basename(file)} - {df.shape[0]:,} rows")
        except Exception as e:
            print(f"  - Error loading {os.path.basename(file)}: {e}")
    
    if dataframes:
        combined_df = pd.concat(dataframes, ignore_index=True)
        print(f"OK: Combined total: {combined_df.shape[0]:,} rows\n")
        return combined_df
    
    return None

# Load datasets from subdirectories
print("="*60)
print("LOADING AADHAR DATA")
print("="*60 + "\n")

enrol = load_csv_from_folder("data/api_data_aadhar_enrolment")
demo = load_csv_from_folder("data/api_data_aadhar_demographic")
bio = load_csv_from_folder("data/api_data_aadhar_biometric")

# ---- STANDARDIZATION ----
print("="*60)
print("STANDARDIZING DATA")
print("="*60 + "\n")

print(">> Normalizing state, district, pincode, and date fields...")
for df in [enrol, demo, bio]:
    if df is not None:
        df['state'] = df['state'].str.upper().str.strip()
        df['district'] = df['district'].str.upper().str.strip()
        df['pincode'] = df['pincode'].astype(str).str.zfill(6)
        df['date'] = pd.to_datetime(df['date'], errors='coerce')

print("OK: State and district names normalized")
print("OK: Pincodes standardized to 6-digit format")
print("OK: Dates converted to datetime format\n")

# Extract year & month
print(">> Extracting year and month from dates...")
for df in [enrol, demo, bio]:
    if df is not None:
        df['year'] = df['date'].dt.year
        df['month'] = df['date'].dt.month

print("OK: Year and month columns added\n")

# ---- STEP 7: OPERATIONAL MBU BACKLOG (CORRECTED) ----
print("="*60)
print("OPERATIONAL MBU BACKLOG CALCULATION")
print("="*60 + "\n")

print(">> Model: Operational Proxy (2025 Enrolment vs Compliance)")
print(">> Note: Historical cohort aging not available in dataset")
print(">> Using age-band enrolment-derived population proxy\\n")

# 7.1 Calculate EXPECTED MBU Proxy
# Using enrolment-derived age 5-17 population proxy for MBU-eligible population
print(">> Calculating expected MBU proxy (age 5-17 enrolment-derived population proxy)...")
expected_mbu_proxy = (
    enrol
    .groupby(['state', 'district'])
    ['age_5_17']
    .sum()
    .reset_index(name='expected_mbu_proxy')
)

print(f"OK: Expected MBU proxy calculated for {len(expected_mbu_proxy)} districts")
print("\nExpected MBU Proxy (sample - top 5):")
print(expected_mbu_proxy.head())

# 7.2 Calculate ACTUAL Biometric Updates
print("\n>> Calculating actual biometric updates...")
actual_mbu = (
    bio
    .groupby(['state', 'district'])
    ['bio_age_5_17']
    .sum()
    .reset_index(name='actual_mbu')
)

print(f"OK: Actual MBU calculated for {len(actual_mbu)} districts")
print("\nActual MBU (sample - top 5):")
print(actual_mbu.head())

# 7.3 Merge & Compute BACKLOG with Coverage
print("\n>> Computing MBU backlog with coverage metrics...")
mbu_gap = expected_mbu_proxy.merge(
    actual_mbu,
    on=['state', 'district'],
    how='left'
)

# Fill missing actual updates with 0
mbu_gap['actual_mbu'] = mbu_gap['actual_mbu'].fillna(0)

# Calculate pending (backlog)
mbu_gap['pending_mbu'] = (
    mbu_gap['expected_mbu_proxy'] - mbu_gap['actual_mbu']
)

# No negative backlog
mbu_gap.loc[mbu_gap['pending_mbu'] < 0, 'pending_mbu'] = 0

# Calculate coverage percentage (raw and capped)
mbu_gap['coverage_pct_raw'] = (
    (mbu_gap['actual_mbu'] / mbu_gap['expected_mbu_proxy']) * 100
).round(1)

# Cap at 100% for policy interpretation (addresses time-normalization issue)
mbu_gap['coverage_pct'] = mbu_gap['coverage_pct_raw'].clip(upper=100)

# Handle division by zero
mbu_gap['coverage_pct'] = mbu_gap['coverage_pct'].fillna(0)
mbu_gap['coverage_pct_raw'] = mbu_gap['coverage_pct_raw'].fillna(0)

print("OK: Coverage percentage calculated (capped at 100% for policy interpretation)")

# 7.4 Apply Guardrails
print("\n>> Applying guardrails...")

# Remove tiny populations (noise reduction)
before_filter = len(mbu_gap)
mbu_gap = mbu_gap[mbu_gap['expected_mbu_proxy'] > 100]
after_filter = len(mbu_gap)
print(f"  + Filtered out {before_filter - after_filter} districts with population proxy < 100")

# Add risk level classification (based on coverage percentage)
mbu_gap['risk_level'] = 'LOW'
mbu_gap.loc[mbu_gap['coverage_pct'] < 30, 'risk_level'] = 'HIGH'
mbu_gap.loc[mbu_gap['coverage_pct'] < 10, 'risk_level'] = 'CRITICAL'

print("  + Risk levels assigned (CRITICAL < 10%, HIGH < 30%, LOW >= 30%)")
print("  + Note: Risk level based on coverage %, not absolute backlog size")

# Add priority flag (combines risk + operational load)
mbu_gap['priority_flag'] = (
    (mbu_gap['risk_level'].isin(['CRITICAL', 'HIGH'])) |
    (mbu_gap['pending_mbu'] > 5000)
)

print("  + Priority flags assigned (CRITICAL/HIGH risk OR backlog > 5,000)")

# Sort by backlog (highest first)
mbu_gap = mbu_gap.sort_values(
    'pending_mbu',
    ascending=False
)

print(f"\nOK: Final backlog calculated for {len(mbu_gap)} districts\n")

# Display results
print("="*60)
print("TOP 10 MBU BACKLOG DISTRICTS (WITH RISK & PRIORITY)")
print("="*60)
print(mbu_gap[['state', 'district', 'expected_mbu_proxy', 'actual_mbu', 
               'pending_mbu', 'coverage_pct', 'risk_level', 'priority_flag']].head(10).to_string(index=False))

# Summary statistics
print("\n" + "="*60)
print("RISK DISTRIBUTION")
print("="*60)
print("Note: Risk level based on coverage %, not absolute backlog size")
risk_summary = mbu_gap['risk_level'].value_counts()
print(risk_summary)

print("\n" + "="*60)
print("PRIORITY DISTRIBUTION")
print("="*60)
print("Note: Priority = CRITICAL/HIGH risk OR backlog > 5,000")
priority_summary = mbu_gap['priority_flag'].value_counts()
print(f"Priority Districts: {priority_summary.get(True, 0)}")
print(f"Non-Priority Districts: {priority_summary.get(False, 0)}")

print("\n" + "="*60)
print("COVERAGE STATISTICS (Capped at 100%)")
print("="*60)
print(f"Average Coverage: {mbu_gap['coverage_pct'].mean():.1f}%")
print(f"Median Coverage: {mbu_gap['coverage_pct'].median():.1f}%")
print(f"Districts with 0% Coverage: {len(mbu_gap[mbu_gap['coverage_pct'] == 0])}")
print(f"Districts with >50% Coverage: {len(mbu_gap[mbu_gap['coverage_pct'] > 50])}")
print(f"Districts with 100% Coverage: {len(mbu_gap[mbu_gap['coverage_pct'] == 100])}")
print("\n")

# Quick sanity check
print("="*60)
print("DATASET SUMMARY")
print("="*60)

if enrol is not None:
    print(f"\n[Enrolment Data]: {enrol.shape}")
    print(f"   Columns: {list(enrol.columns)}")
    
if demo is not None:
    print(f"\n[Demographic Data]: {demo.shape}")
    print(f"   Columns: {list(demo.columns)}")
    
if bio is not None:
    print(f"\n[Biometric Data]: {bio.shape}")
    print(f"   Columns: {list(bio.columns)}")

print("\n" + "="*60)
print("DATA LOADING COMPLETE")
print("="*60)

# ---- EXPORT FINAL METRICS FOR DASHBOARD ----
print("\n" + "="*60)
print("EXPORTING METRICS FOR DASHBOARD")
print("="*60 + "\n")

# Create outputs directory if it doesn't exist
import os
os.makedirs("outputs", exist_ok=True)

# Prepare final metrics with standardized column names
district_metrics = mbu_gap.copy()
district_metrics = district_metrics.rename(columns={
    'expected_mbu_proxy': 'total_enrolments',
    'actual_mbu': 'total_biometric_updates',
    'pending_mbu': 'backlog_estimate'
})

# Add year column
district_metrics['year'] = 2025

# Select final columns for export
final_cols = [
    "state",
    "district",
    "year",
    "total_enrolments",
    "total_biometric_updates",
    "backlog_estimate",
    "coverage_pct",
    "coverage_pct_raw",
    "risk_level",
    "priority_flag"
]

# Export to CSV
district_metrics[final_cols].to_csv(
    "outputs/district_metrics.csv",
    index=False
)

print(">> Exported district metrics to outputs/district_metrics.csv")
print(f">> Total districts: {len(district_metrics)}")
print(f">> Columns: {', '.join(final_cols)}")
print("\n" + "="*60)
print("EXPORT COMPLETE - Dashboard Ready")
print("="*60)
