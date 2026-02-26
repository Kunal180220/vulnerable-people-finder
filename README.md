# 🆘 Vulnerable People Finder
### AI-Powered Disaster Vulnerability Mapping — India

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red.svg)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Data](https://img.shields.io/badge/Data-Census%202011-orange.svg)](https://censusindia.gov.in)
[![NDMA](https://img.shields.io/badge/Risk-NDMA%20Hazard%20Atlas-red.svg)](https://ndma.gov.in)

> **Helping disaster management authorities identify, prioritize, and evacuate the most vulnerable people — before it's too late.**

---

## 🌍 What Problem Does This Solve?

During disasters in India, authorities often don't know:
- **Who** is most at risk in which specific area
- **Where** to send ambulances and rescue teams first
- **How many** wheelchair-accessible vehicles are needed
- **Which zones** are actually at risk for a *specific* disaster type

A flood in Bihar needs different priorities than a heatwave in Rajasthan or an earthquake in J&K. This tool solves that by combining **real Census data + geographic disaster risk + AI scoring** into one interactive map.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🗺️ **Interactive Map** | Folium map with heatmap, risk circles, clustered markers |
| 🤖 **AI Vulnerability Scoring** | Composite score from 8+ factors per zone |
| 🌪️ **Disaster Type Switcher** | Flood / Earthquake / Cyclone / Heatwave / Landslide |
| 📍 **State-wise Filtering** | All Indian states including Jammu & Kashmir |
| 🌐 **Geographic Relevance** | Chennai never shows Landslide risk. Kargil never shows Cyclone risk |
| 🚨 **Evacuation Planner** | Step-by-step action plan per zone with resource estimates |
| 📢 **Multilingual Alerts** | Auto-generates SMS text in English, Hindi, Tamil |
| 🔬 **What-If Simulator** | Set disaster radius → see affected population instantly |
| 📂 **Custom Data Upload** | Upload your own CSV / GeoJSON data |
| 📄 **Export Reports** | One-click HTML report, CSV, GeoJSON for field officers |

---

## 🧠 How the AI Scoring Works

### Final Formula

```
Vulnerability Score = Demographic Score × Geographic Multiplier × 0.85
```

This two-layer approach ensures **geographic accuracy** — a highly populated but geographically safe zone scores lower than a smaller but geographically exposed zone.

---

### Layer 1 — Demographic Score

Calculated from 7 factors, each weighted by disaster type:

| Factor | Data Source | Why It Matters |
|---|---|---|
| 👴 Elderly % (60+) | Census 2011 Table C-13 | Slower mobility, chronic illness |
| ♿ Disabled % | Census 2011 Table C-20 | Needs assisted evacuation |
| 💰 Poverty Rate | SECC 2011 | No resources to self-evacuate |
| 🏥 Hospital Distance | District Health Data | Medical access during disaster |
| 🏗️ Building Quality | Census Housing Data | Structural collapse risk |
| 👶 Children (0-6) | Census 2011 Age Data | High dependency, heat/disease risk |
| 📚 Literacy Rate | Census 2011 | Disaster awareness proxy |

---

### Layer 2 — Geographic Multiplier (Key Fix)

Each zone has **pre-loaded geographic risk scores (1–10)** from NDMA Hazard Atlas. These become multipliers so the disaster type matches the actual terrain:

| Disaster Type | Geographic Field Used | Example |
|---|---|---|
| Flood | `flood_history_score` | Kosi River Belt = 10/10 |
| Earthquake | `earthquake_risk` | Kutch = 10/10 (Zone V) |
| Cyclone | `cyclone_risk` | Balasore = 10/10 (Bay of Bengal) |
| Heatwave | `drought_risk` | Jaisalmer = 10/10 |
| Landslide | `terrain_score` | Chennai = 1/10, Wayanad = 10/10 |

**Result:** Chennai gets a near-zero Landslide score (flat coastal city). Jaisalmer gets a near-zero Flood score (desert). Kargil gets maximum Earthquake score (Himalayan seismic zone).

---

### Disaster Type Weight Multipliers

Each disaster type shifts how much each demographic factor matters:

| Factor | Flood | Earthquake | Cyclone | Heatwave | Landslide |
|---|---|---|---|---|---|
| Elderly | 1.2× | 1.3× | 1.2× | **2.0×** | 1.1× |
| Disabled | 1.3× | **1.4×** | 1.2× | 1.5× | 1.3× |
| Poverty | 1.1× | 1.2× | 1.3× | **1.4×** | 1.2× |
| Hospital Distance | 1.0× | **1.5×** | 1.2× | 1.3× | **1.8×** |
| Building Quality | 1.5× | **2.0×** | **1.8×** | 1.2× | 1.6× |

*Rationale: Elderly face 2× risk in heatwaves. Building quality matters most in earthquakes. Hospital distance matters most in landslides (roads get cut off).*

---

### Risk Level Classification

| Score | Risk Level | Color | Action |
|---|---|---|---|
| 72 – 100 | 🔴 Critical | Red | Immediate evacuation |
| 48 – 71 | 🟠 High | Orange | Urgent evacuation |
| 24 – 47 | 🟡 Medium | Yellow | Planned evacuation |
| 0 – 23 | 🟢 Low | Green | Monitor & standby |

---

## 📊 Data Sources & References

### Population & Demographics
| Dataset | Source | Link |
|---|---|---|
| District Population | Census of India 2011 — Primary Census Abstract | [censusindia.gov.in](https://censusindia.gov.in) |
| Age Distribution (Elderly %) | Census 2011 Table C-13 | [Census Tables](https://censusindia.gov.in/census.website/data/census-tables) |
| Disability Data | Census 2011 Table C-20 | [Census Tables](https://censusindia.gov.in/census.website/data/census-tables) |
| Literacy Rate | Census 2011 District Literacy | [Census Tables](https://censusindia.gov.in/census.website/data/census-tables) |
| Poverty / Deprivation | SECC 2011 (Socio Economic Caste Census) | [secc.gov.in](https://secc.gov.in) |
| Female-headed Households | Census 2011 Household Data | [censusindia.gov.in](https://censusindia.gov.in) |

### Disaster Risk Data
| Dataset | Source | Link |
|---|---|---|
| Flood Hazard Zones | NDMA National Disaster Risk Atlas | [ndma.gov.in](https://ndma.gov.in) |
| Seismic Zones (Earthquake) | BIS IS 1893:2016 Seismic Zone Map | [bis.gov.in](https://bis.gov.in) |
| Cyclone Track Data | IMD Cyclone Atlas | [imd.gov.in](https://imd.gov.in) |
| Drought Prone Areas | NDMA Drought Atlas | [ndma.gov.in](https://ndma.gov.in) |
| Landslide Hazard Zones | GSI (Geological Survey of India) | [gsi.gov.in](https://www.gsi.gov.in) |

### Geographic Data
| Dataset | Source | Link |
|---|---|---|
| District Boundaries | GADM v4.1 | [gadm.org](https://gadm.org) |
| Road Network | OpenStreetMap | [openstreetmap.org](https://openstreetmap.org) |
| Coordinates | Survey of India / Google Maps API | — |

### Academic References
- Birkmann, J. (2006). *Measuring Vulnerability to Natural Hazards.* UNU Press.
- UNDP (2004). *Reducing Disaster Risk: A Challenge for Development.* UNDP Bureau for Crisis Prevention.
- Cutter, S.L. et al. (2003). *Social Vulnerability to Environmental Hazards.* Social Science Quarterly, 84(1).
- NDMA (2019). *National Disaster Management Plan.* Government of India.
- Census of India (2011). *Primary Census Abstract.* Office of the Registrar General & Census Commissioner.

---

## 🗂️ Project Structure

```
vulnerable-people-finder/
│
├── app.py                          ← Main Streamlit application (5 tabs)
├── requirements.txt                ← Python dependencies
├── README.md                       ← This file
├── .gitignore
│
├── utils/
│   ├── __init__.py
│   ├── data_generator.py           ← Census 2011 real data for all districts
│   ├── vulnerability_engine.py     ← AI scoring: demographic × geographic
│   ├── map_builder.py              ← Folium interactive map
│   ├── evacuation_ai.py            ← Evacuation plan + multilingual alerts
│   ├── scenario_engine.py          ← What-If disaster simulator
│   └── report_generator.py         ← HTML/CSV/GeoJSON report export
│
└── data/
    └── README_DATA.md              ← Guide for uploading custom data
```

---

## 🚀 Quick Start

```bash
# 1. Clone
git clone https://github.com/Kunal180220/vulnerable-people-finder.git
cd vulnerable-people-finder

# 2. Install
pip install -r requirements.txt

# 3. Run
streamlit run app.py
```

App opens at `http://localhost:8501`

---

## 📂 Using Real / Custom Data

You can upload your own data via the sidebar. Supported formats:

### CSV Format
```csv
name,state,lat,lon,population,elderly_pct,disabled_pct,poverty_rate,hospital_distance_km,literacy_rate
Srinagar Urban,Jammu & Kashmir,34.08,74.79,507900,7.2,2.8,25.4,1.8,70.4
```

### GeoJSON Format
```json
{
  "type": "FeatureCollection",
  "features": [{
    "type": "Feature",
    "geometry": {"type": "Point", "coordinates": [74.79, 34.08]},
    "properties": {
      "name": "Srinagar Urban",
      "population": 507900,
      "elderly_pct": 7.2,
      "poverty_rate": 25.4
    }
  }]
}
```

---

## 🏛️ Districts Covered (Census 2011)

| State | Districts | Notable Zones |
|---|---|---|
| Jammu & Kashmir | 10 | Kargil (seismic), Kupwara (remote), Doda (tribal) |
| Uttar Pradesh | 6 | Bahraich (poverty 62%), Kosi Belt (flood 10/10) |
| Bihar | 5 | Darbhanga (flood), Kosi River Belt (worst poverty) |
| Odisha | 5 | Balasore (cyclone), Kalahandi (drought/poverty) |
| Assam | 5 | Brahmaputra char lands, Barpeta (flood 10/10) |
| Rajasthan | 5 | Jaisalmer (hospital 42km away), Banswara (tribal) |
| West Bengal | 4 | Sundarbans (cyclone+flood), Murshidabad |
| Maharashtra | 5 | Nandurbar (poverty 64%), Konkan (landslide) |
| Gujarat | 4 | Kutch (earthquake 10/10), Banaskantha |
| Tamil Nadu | 5 | Nagapattinam (tsunami legacy), Nilgiris |
| Madhya Pradesh | 3 | Baiga tribal (poverty 72%), Bundelkhand |
| Kerala | 5 | Wayanad (landslide), Alappuzha (literacy 96%) |

---

## 🛣️ Roadmap

- [ ] Real-time flood data from CWSAB / CWC API
- [ ] Google Earth Engine satellite layer integration
- [ ] Live shelter capacity tracker
- [ ] SMS dispatch via Twilio
- [ ] All 640 Indian districts coverage
- [ ] Mobile-optimised field officer view
- [ ] Offline PWA mode
- [ ] Hindi full UI

---

## 🤝 Contributing

PRs welcome. Priority areas:
- More district data (currently 12 states, need all 28+8)
- Real hospital location data from NHM
- Improved building quality index from Census housing tables

---

## 📜 License

MIT License — free for government, NGO, academic and humanitarian use.

---

## 👤 Author

**Kunal Lende**
GitHub: [@Kunal180220](https://github.com/Kunal180220)

---

## 🙏 Acknowledgements

- Census of India 2011 — Office of the Registrar General
- NDMA — National Disaster Management Authority, Government of India
- SECC 2011 — Ministry of Rural Development
- IMD — India Meteorological Department
- GSI — Geological Survey of India
- OpenStreetMap Contributors
- GADM Database of Global Administrative Areas

---

*"The best time to prepare for a disaster is before it happens."*
*— NDMA, Government of India*
