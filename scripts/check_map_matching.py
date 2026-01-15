import pandas as pd
import json

print("="*60)
print("DISTRICT NAME MATCHING DIAGNOSTIC")
print("="*60 + "\n")

# Load CSV data
print(">> Loading CSV data...")
df = pd.read_csv("outputs/district_metrics.csv")
print(f"[OK] Loaded {len(df)} districts from CSV\n")

# Load GeoJSON
print(">> Loading GeoJSON...")
with open("data/india_districts.geojson", "r", encoding="utf-8") as f:
    geo = json.load(f)
print(f"[OK] Loaded {len(geo['features'])} features from GeoJSON\n")

# Create district keys from both sources
print(">> Creating district keys...")

# From CSV
csv_keys = set()
for _, row in df.iterrows():
    key = f"{row['state'].upper().strip()} | {row['district'].upper().strip()}"
    csv_keys.add(key)

print(f"[OK] CSV has {len(csv_keys)} unique district keys")

# From GeoJSON
geo_keys = set()
for feature in geo['features']:
    props = feature['properties']
    if 'district_key' in props:
        geo_keys.add(props['district_key'])

print(f"[OK] GeoJSON has {len(geo_keys)} unique district keys\n")

# Find matches and mismatches
matching = csv_keys & geo_keys
csv_only = csv_keys - geo_keys
geo_only = geo_keys - csv_keys

print("="*60)
print("MATCHING RESULTS")
print("="*60)
print(f"\nMatching districts: {len(matching)} ({len(matching)/len(csv_keys)*100:.1f}%)")
print(f"In CSV only: {len(csv_only)}")
print(f"In GeoJSON only: {len(geo_only)}\n")

if len(matching) > 0:
    print("Sample matching districts:")
    for key in list(matching)[:5]:
        print(f"  [OK] {key}")
    print()

if len(csv_only) > 0:
    print("Sample CSV-only districts (first 10):")
    for key in sorted(list(csv_only))[:10]:
        print(f"  [X] {key}")
    print()

if len(geo_only) > 0:
    print("Sample GeoJSON-only districts (first 10):")
    for key in sorted(list(geo_only))[:10]:
        print(f"  [X] {key}")
    print()

# Check if district_key exists in GeoJSON properties
print("="*60)
print("GEOJSON PROPERTY CHECK")
print("="*60)
sample_props = geo['features'][0]['properties']
print("\nSample GeoJSON properties:")
for key, value in sample_props.items():
    print(f"  {key}: {value}")

if 'district_key' not in sample_props:
    print("\n[WARNING] 'district_key' not found in GeoJSON properties!")
    print("This is why the map isn't displaying.")
    print("\nAvailable keys:", list(sample_props.keys()))

print("\n" + "="*60)
print("RECOMMENDATION")
print("="*60)

if len(matching) > len(csv_keys) * 0.8:
    print("\n[OK] Good match rate! Map should work.")
    print("  If map is still blank, check browser console for errors.")
elif 'district_key' not in sample_props:
    print("\n[ERROR] district_key missing from GeoJSON!")
    print("  Solution: Re-run convert_shapefile.py")
else:
    print("\n[WARNING] Low match rate!")
    print("  This explains why the map is blank/empty.")
    print("\nPossible causes:")
    print("  1. State names don't match (e.g. 'ANDHRA PRADESH' vs 'TELANGANA')")
    print("  2. District names have different spellings")
    print("  3. Some districts were renamed after 2011 census")
    print("\nQuick fix: Use state-level aggregation instead of district-level")
