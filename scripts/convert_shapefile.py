"""
Shapefile to GeoJSON Converter for India Districts

This script converts the downloaded shapefile to GeoJSON format.
It requires the 'geopandas' library.
"""

print("="*60)
print("SHAPEFILE TO GEOJSON CONVERTER")
print("="*60 + "\n")

# Check if geopandas is installed
try:
    import geopandas as gpd
    print("[OK] GeoPandas is installed\n")
except ImportError:
    print("[ERROR] GeoPandas not installed!")
    print("\nPlease install it:")
    print("  pip install geopandas\n")
    print("Note: This will also install required dependencies:")
    print("  - fiona")
    print("  - pyproj") 
    print("  - shapely\n")
    exit(1)

import os

# Check if shapefile exists
shapefile_path = "data/2011_Dist.shp"

if not os.path.exists(shapefile_path):
    print(f"[ERROR] Shapefile not found at: {shapefile_path}")
    print("\nPlease:")
    print("1. Download ALL Census_2011 files from GitHub")
    print("2. Place them in project_drishti/data/ folder")
    print("   (You need .shp, .shx, .dbf, .prj files together)\n")
    exit(1)

print(f"[OK] Found shapefile: {shapefile_path}\n")

# Read shapefile
print(">> Reading shapefile...")
try:
    gdf = gpd.read_file(shapefile_path)
    print(f"[OK] Loaded {len(gdf)} districts\n")
except Exception as e:
    print(f"[ERROR] Failed to read shapefile: {e}\n")
    exit(1)

# Display column names
print(">> Shapefile columns:")
for col in gdf.columns:
    print(f"   - {col}")
print()

# Create district_key for matching
print(">> Creating district_key for matching...")

# Common column name variations
state_col = None
district_col = None

# Try to find state column
for col in ['state', 'STATE', 'st_nm', 'ST_NM', 'State_Name', 'STATE_NAME']:
    if col in gdf.columns:
        state_col = col
        break

# Try to find district column
for col in ['district', 'DISTRICT', 'dt_nm', 'DT_NM', 'District_Name', 'DISTRICT_NAME']:
    if col in gdf.columns:
        district_col = col
        break

if state_col and district_col:
    print(f"[OK] Using: {state_col} + {district_col}")
    
    # Create standardized columns
    gdf['state'] = gdf[state_col].str.upper().str.strip()
    gdf['district'] = gdf[district_col].str.upper().str.strip()
    gdf['district_key'] = gdf['state'] + ' | ' + gdf['district']
    
    print(f"[OK] Created district_key column\n")
else:
    print("[WARNING] Could not auto-detect state/district columns")
    print("Available columns:", list(gdf.columns))
    print("\nYou may need to manually set column names in the script\n")

# Convert to GeoJSON
output_path = "data/india_districts.geojson"

print(f">> Converting to GeoJSON...")
try:
    gdf.to_file(output_path, driver='GeoJSON')
    file_size = os.path.getsize(output_path)
    print(f"[OK] Conversion successful!")
    print(f"[OK] Output: {output_path}")
    print(f"[OK] File size: {file_size:,} bytes\n")
except Exception as e:
    print(f"[ERROR] Conversion failed: {e}\n")
    exit(1)

# Display sample
print(">> Sample district_key values (first 5):")
if 'district_key' in gdf.columns:
    for key in gdf['district_key'].head(5):
        print(f"   {key}")
else:
    print("   (district_key not created)")

print("\n" + "="*60)
print("CONVERSION COMPLETE!")
print("="*60)
print("\nNext steps:")
print("1. Restart your Streamlit dashboard")
print("2. Refresh your browser")
print("3. The India map should now appear!")
print("\nIf map still doesn't show, check that district names")
print("in your data match the GeoJSON district names.")
