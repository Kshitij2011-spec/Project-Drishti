# Manual Download Instructions for India Districts GeoJSON

## The Problem
Automated downloads are failing because GitHub repository structures have changed. The GeoJSON file needs to be downloaded manually.

## SOLUTION: Manual Download (3 Easy Steps)

### Option 1: DataMeet Maps (Recommended)

1. **Visit**: https://github.com/datameet/maps
2. **Navigate**: 
   - Click on "Districts" folder → "Census_2011" folder
   - OR search for "2011_Dist.geojson" file
3. **Download**:
   - Click on the .geojson file
   - Click "Raw" button (top right)
   - Right-click → "Save As"
   - Save to: `project_drishti/data/india_districts.geojson`

### Option 2: Use Browser Download

1. Go to this direct link (may work): 
   ```
   https://github.com/datameet/maps/tree/master/Districts/Census_2011
   ```

2. Find a file named like:
   - `2011_Dist.geojson` 
   - OR `india_district.geojson`

3. Download and rename to: `india_districts.geojson`

### Option 3: Alternative Sources

Try these GitHub repositories:
- https://github.com/Amit2197/indian-geojsons
- https://github.com/udit-001/india-maps-data
- Search GitHub for: "india districts geojson 2011"

## After Download

1. Make sure the file is saved as: `project_drishti/data/india_districts.geojson`

2. Verify the file:
   - Size should be 5-50 MB
   - Open in text editor - should start with `{"type":"FeatureCollection"`

3. **Restart Streamlit dashboard**:
   ```bash
   # Stop current dashboard (Ctrl+C in terminal)
   streamlit run app.py
   ```

4. **Refresh browser** - Map should now appear!

## Troubleshooting

### If map still doesn't show:

**Check file structure:**
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "properties": {
        "state": "STATE_NAME",
        "district": "DISTRICT_NAME"
      },
      "geometry": { ... }
    }
  ]
}
```

**If property names are different** (e.g., `st_nm`, `dt_nm`):
- Note the actual property names
- Update `app.py` line with `featureidkey` to match

### Still Having Issues?

The dashboard works perfectly WITHOUT the map! The map is an enhancement. You can:
1. Skip the map visualization (dashboard is still complete)
2. OR work on getting the GeoJSON later
3. Focus on perfecting other visualizations first

## Quick Test

Once you have the file, run this in Python to test:

```python
import json

with open("data/india_districts.geojson", "r") as f:
    data = json.load(f)
    
print(f"Features: {len(data['features'])}")
print(f"First district: {data['features'][0]['properties']}")
```

Should show ~600-700 districts if correct.

---

**Bottom Line**: The map is a nice-to-have enhancement. Your dashboard is already production-ready without it. Don't let this block you from proceeding with other features or the hackathon presentation!
