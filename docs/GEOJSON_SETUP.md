# India Districts GeoJSON Setup Instructions

## Download GeoJSON File

We need the India districts GeoJSON file for map visualization. Here are the best sources:

### Option 1: DataMeet (Recommended)
1. Go to: https://github.com/datameet/maps
2. Download the India districts GeoJSON file
3. Place it in `data/india_districts.geojson`

### Option 2: Direct Download
Use this command to download directly:

```bash
# Download from DataMeet repository
curl -o data/india_districts.geojson https://raw.githubusercontent.com/geohacker/india/master/india_district.geojson
```

### Option 3: Alternative Source
If the above doesn't work, try:
- https://github.com/guneetnarula/indian-district-boundaries
- https://github.com/udit-001/india-maps-data

## File Requirements

The GeoJSON file should have this structure:
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "properties": {
        "state": "STATE_NAME",
        "district": "DISTRICT_NAME",
        "district_key": "STATE_NAME | DISTRICT_NAME"
      },
      "geometry": { ... }
    }
  ]
}
```

## After Download

1. Place the file in: `project_drishti/data/india_districts.geojson`
2. Restart the Streamlit app if it's running
3. The map should appear automatically

## Troubleshooting

If district names don't match:
- Check the property names in the GeoJSON (might be `st_nm`, `dt_nm`, etc.)
- Update the `featureidkey` in app.py accordingly
- Ensure state and district names are in UPPERCASE in both files
