# 🆘 Vulnerable People Finder
### AI-Powered Disaster Vulnerability Mapping Tool

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red.svg)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Open Source](https://img.shields.io/badge/Open%20Source-❤️-orange.svg)]()

> **Helping disaster management authorities identify, prioritize, and evacuate the most vulnerable people — before it's too late.**

---

## 🌍 What Is This?

Most disaster tools show you *where* the disaster is. This tool tells you *who* is most at risk and *what to do about it*.

**Vulnerable People Finder** is an interactive geospatial dashboard that:
- Maps demographic vulnerability across zones using AI scoring
- Adjusts risk weights dynamically based on disaster type
- Generates actionable evacuation plans with resource estimates
- Simulates "what-if" disaster scenarios in real-time
- Produces printable emergency reports for field officers

Built for: District Collectors, NDMA Officers, NGOs, Emergency Responders, Urban Planners

---

## ✨ Features

| Feature | Description |
|---|---|
| 🗺️ **Interactive Vulnerability Map** | Folium map with heatmap, risk circles, clustered markers |
| 🤖 **AI Vulnerability Scoring** | Composite score from 8+ factors, recalculated per disaster type |
| 🌪️ **Disaster Type Switcher** | Flood / Earthquake / Cyclone / Heatwave / Landslide — weights shift dynamically |
| 🚨 **Evacuation Planner** | Per-zone action plan with step-by-step priority sequence |
| 📢 **Multilingual Alerts** | Auto-generates SMS/PA text in English, Hindi, and Tamil |
| 🔬 **What-If Simulator** | Draw disaster radius → see affected population + resource gap |
| 📂 **Custom Data Upload** | Upload CSV / GeoJSON — plug in your own census or survey data |
| 🎚️ **Adjustable Weights** | Sidebar sliders to tune vulnerability scoring to your region |
| 📄 **Export Reports** | One-click HTML report, CSV, or GeoJSON for authorities |
| 🌙 **Dark/Light Map** | Multiple basemap options including CartoDB Dark |

---

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/vulnerable-people-finder.git
cd vulnerable-people-finder
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501` 🎉

---

## 📁 Project Structure

```
vulnerable-people-finder/
│
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
│
├── utils/
│   ├── data_generator.py           # Sample zone data generation
│   ├── vulnerability_engine.py     # AI vulnerability scoring engine
│   ├── map_builder.py              # Folium interactive map builder
│   ├── evacuation_ai.py            # Evacuation plan generator
│   ├── scenario_engine.py          # What-if disaster simulator
│   └── report_generator.py         # HTML/PDF report generator
│
└── data/                           # Place your real data files here
    ├── README_DATA.md
    └── sample_zones.geojson        # Sample GeoJSON (auto-generated)
```

---

## 🧠 How the AI Scoring Works

Each zone receives a **Vulnerability Index (0–100)** computed from:

| Factor | What It Measures |
|---|---|
| 👴 Elderly Population % | Age-related vulnerability |
| ♿ Disability Rate | Mobility and assistance needs |
| 💰 Poverty Index | Economic resilience |
| 🏥 Hospital Distance | Medical access during disaster |
| 🌊 Flood History | Historical exposure risk |
| 🏗️ Building Quality | Structural vulnerability |
| 👶 Children Under 5 | High-dependency population |
| 📚 Literacy Rate | Disaster awareness proxy |

**Disaster Type Multipliers** shift these weights dynamically:
- **Heatwave** → Elderly weight ×2.0
- **Earthquake** → Building quality ×2.0
- **Flood** → Flood history ×2.0
- **Landslide** → Hospital distance ×1.8 (remote areas cut off)

---

## 📂 Using Real Data

Replace sample data with real sources:

### Option A — Upload via UI
Drag and drop a `.csv` or `.geojson` file in the sidebar.

Your CSV should have columns:
```
name, lat, lon, population, elderly_count, disabled_count, poverty_rate, hospital_distance_km
```

### Option B — Open Data Sources

| Dataset | Source | Use |
|---|---|---|
| Population density | [WorldPop](https://worldpop.org) | Base population grid |
| Admin boundaries | [GADM](https://gadm.org) | Zone shapefiles |
| Census data | [Census India](https://censusindia.gov.in) | Age, disability, poverty |
| Disaster history | [NDMA India](https://ndma.gov.in) | Flood/cyclone records |
| Road network | [OpenStreetMap](https://openstreetmap.org) | Hospital distance routing |
| Building density | [Microsoft Buildings](https://github.com/microsoft/GlobalMLBuildingFootprints) | Urban density proxy |

---

## 🛣️ Roadmap

- [ ] Real WorldPop API integration
- [ ] GEE (Google Earth Engine) satellite data overlay
- [ ] Live shelter capacity API integration
- [ ] SMS alert dispatch via Twilio
- [ ] Offline PWA mode
- [ ] Hindi / regional language full UI
- [ ] Mobile-responsive field officer view
- [ ] Historical disaster overlay (NDMA records)

---

## 🤝 Contributing

Pull requests welcome! Areas needing help:
- Real census data connectors (state-wise India)
- GeoJSON shapefiles for Indian districts
- Improved AI scoring model (ML-based)
- SMS/WhatsApp alert integration

---

## 📜 License

MIT License — free for government, NGO, and research use.

---

## 🙏 Acknowledgements

Built with ❤️ for disaster management authorities and communities at risk.

Data sources: OpenStreetMap Contributors · WorldPop · GADM · Census of India · NDMA

---

*"The best time to prepare for a disaster is before it happens."*
