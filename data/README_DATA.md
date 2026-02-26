# 📂 Data Directory

Place your real data files here.

## Expected CSV Format

```csv
name,lat,lon,population,elderly_count,disabled_count,poverty_rate,hospital_distance_km,flood_history_score,building_quality,literacy_rate
Zone A,20.25,85.84,8500,1200,680,42.5,3.2,7.1,5.8,72.3
Zone B,20.30,85.82,5200,980,410,31.0,1.1,4.2,7.5,85.6
```

## GeoJSON Format

```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "geometry": {"type": "Point", "coordinates": [85.84, 20.25]},
      "properties": {
        "name": "Zone A",
        "population": 8500,
        "elderly_count": 1200,
        "disabled_count": 680,
        "poverty_rate": 42.5,
        "hospital_distance_km": 3.2
      }
    }
  ]
}
```

## Recommended Open Data Sources

- **WorldPop**: https://worldpop.org (100m resolution population grids)
- **GADM**: https://gadm.org (administrative boundaries)
- **Census of India**: https://censusindia.gov.in
- **NDMA**: https://ndma.gov.in (disaster records)
- **OpenStreetMap**: https://openstreetmap.org
