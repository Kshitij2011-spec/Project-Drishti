import requests
import os

# Create data directory if it doesn't exist
os.makedirs("data", exist_ok=True)

print("Downloading India districts GeoJSON...")
print("This may take a few moments...\n")

# Try multiple sources
sources = [
    {
        "name": "DataMeet (2011 Census)",
        "url": "https://github.com/datameet/maps/raw/master/Districts/Census_2011/2011_Dist.geojson"
    },
    {
        "name": "Indian Admin Boundaries",
        "url": "https://raw.githubusercontent.com/ramSeraph/indian_admin_boundaries/master/census_2011/districts.geojson"
    },
    {
        "name": "Guneet Narula",
        "url": "https://raw.githubusercontent.com/guneetnarula/indian-district-boundaries/master/districts.geojson"
    }
]

success = False

for source in sources:
    try:
        print(f"Trying: {source['name']}...")
        response = requests.get(source['url'], timeout=30)
        
        if response.status_code == 200:
            with open("data/india_districts.geojson", "w", encoding="utf-8") as f:
                f.write(response.text)
            
            file_size = os.path.getsize("data/india_districts.geojson")
            print(f"[OK] Success! Downloaded {file_size:,} bytes from {source['name']}")
            print(f"[OK] Saved to: data/india_districts.geojson\n")
            success = True
            break
        else:
            print(f"[FAIL] Failed (HTTP {response.status_code})")
    
    except Exception as e:
        print(f"[FAIL] Failed: {e}")
    
    print()

if success:
    print("="*60)
    print("GeoJSON DOWNLOAD COMPLETE!")
    print("="*60)
    print("\nYou can now:")
    print("1. Refresh your Streamlit dashboard")
    print("2. The India map will appear automatically")
    print("\nIf the dashboard is already running, just refresh your browser.")
else:
    print("="*60)
    print("AUTOMATIC DOWNLOAD FAILED")
    print("="*60)
    print("\nPlease download manually:")
    print("1. Go to: https://github.com/datameet/maps")
    print("2. Navigate to Districts folder")
    print("3. Download any .geojson file")
    print("4. Save as: project_drishti/data/india_districts.geojson")
