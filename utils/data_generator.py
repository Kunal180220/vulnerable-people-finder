"""
India-focused Zone Data Generator
Real Indian states, districts, and coordinates with realistic demographic data.
Covers all major states including Jammu & Kashmir.
"""

import random

# ── Real Indian Districts with actual coordinates ──────────────────────────────
# Format: (district_name, state, lat, lon, urban_factor, base_population,
#          flood_risk(1-10), earthquake_risk(1-10), cyclone_risk(1-10), drought_risk(1-10))

INDIA_ZONES = {

    "Jammu & Kashmir": [
        ("Srinagar Urban",        "Jammu & Kashmir", 34.0837, 74.7973, 0.85, 120000, 7, 9, 1, 2),
        ("Baramulla District",    "Jammu & Kashmir", 34.2090, 74.3430, 0.45, 45000,  6, 9, 1, 2),
        ("Anantnag Rural",        "Jammu & Kashmir", 33.7311, 75.1487, 0.40, 38000,  5, 8, 1, 3),
        ("Kupwara Border Zone",   "Jammu & Kashmir", 34.5253, 74.2578, 0.30, 22000,  4, 9, 1, 2),
        ("Rajouri Hill Cluster",  "Jammu & Kashmir", 33.3779, 74.3130, 0.35, 28000,  5, 8, 1, 4),
        ("Jammu City South",      "Jammu & Kashmir", 32.7266, 74.8570, 0.80, 95000,  6, 7, 1, 3),
        ("Doda Tribal Area",      "Jammu & Kashmir", 33.1494, 75.5478, 0.25, 18000,  6, 9, 1, 2),
        ("Kargil Remote",         "Jammu & Kashmir", 34.5539, 76.1349, 0.20, 14000,  3, 9, 1, 5),
        ("Pulwama Village",       "Jammu & Kashmir", 33.8741, 74.8980, 0.42, 32000,  5, 8, 1, 3),
        ("Udhampur Township",     "Jammu & Kashmir", 32.9160, 75.1416, 0.55, 48000,  5, 7, 1, 4),
    ],

    "Uttar Pradesh": [
        ("Varanasi Old City",     "Uttar Pradesh",   25.3176, 82.9739, 0.88, 180000, 8, 4, 2, 5),
        ("Lucknow Slum Belt",     "Uttar Pradesh",   26.8467, 80.9462, 0.90, 210000, 7, 3, 2, 4),
        ("Prayagraj Flood Plain", "Uttar Pradesh",   25.4358, 81.8463, 0.75, 140000, 9, 4, 2, 5),
        ("Gorakhpur Low-lying",   "Uttar Pradesh",   26.7606, 83.3732, 0.70, 95000,  9, 3, 3, 4),
        ("Agra Migrant Colony",   "Uttar Pradesh",   27.1767, 78.0081, 0.80, 120000, 6, 4, 1, 7),
        ("Bahraich Border",       "Uttar Pradesh",   27.5742, 81.5954, 0.35, 35000,  8, 3, 2, 5),
        ("Ballia Riverside",      "Uttar Pradesh",   25.7651, 84.1487, 0.40, 28000,  9, 3, 3, 4),
    ],

    "Bihar": [
        ("Patna Riverside Slum",  "Bihar",           25.5941, 85.1376, 0.85, 165000, 9, 4, 3, 5),
        ("Darbhanga Flood Zone",  "Bihar",           26.1542, 85.8918, 0.55, 72000,  10,4, 3, 4),
        ("Muzaffarpur Low-lying", "Bihar",           26.1197, 85.3910, 0.60, 88000,  9, 4, 3, 4),
        ("Kosi River Belt",       "Bihar",           25.9116, 86.6727, 0.30, 25000,  10,5, 3, 4),
        ("Gaya Rural Block",      "Bihar",           24.7914, 85.0002, 0.45, 42000,  6, 4, 2, 7),
        ("Sitamarhi Border",      "Bihar",           26.5914, 85.4888, 0.35, 31000,  9, 4, 3, 5),
    ],

    "Odisha": [
        ("Puri Coastal Village",  "Odisha",          19.8135, 85.8312, 0.60, 55000,  7, 4, 10,3),
        ("Kendrapara Delta",      "Odisha",          20.5015, 86.4228, 0.40, 32000,  8, 3, 9, 3),
        ("Bhubaneswar Slum",      "Odisha",          20.2961, 85.8245, 0.88, 145000, 6, 4, 7, 4),
        ("Balasore Cyclone Belt", "Odisha",          21.4942, 86.9335, 0.55, 62000,  7, 3, 10,3),
        ("Gajapati Tribal",       "Odisha",          19.3268, 84.0970, 0.25, 18000,  5, 4, 6, 5),
        ("Kalahandi Drought",     "Odisha",          19.9165, 83.1601, 0.30, 22000,  4, 3, 4, 9),
    ],

    "Assam": [
        ("Guwahati Flood Plain",  "Assam",           26.1445, 91.7362, 0.85, 130000, 10,6, 2, 2),
        ("Brahmaputra Riverbank", "Assam",           26.7509, 92.6033, 0.30, 22000,  10,6, 2, 2),
        ("Barpeta Char Land",     "Assam",           26.3225, 91.0054, 0.35, 28000,  10,5, 2, 2),
        ("Dhubri Border",         "Assam",           26.0200, 89.9800, 0.40, 35000,  9, 5, 2, 2),
        ("Silchar Urban",         "Assam",           24.8333, 92.7789, 0.75, 85000,  8, 6, 3, 3),
        ("Nagaon Rural",          "Assam",           26.3470, 92.6840, 0.40, 32000,  9, 5, 2, 3),
    ],

    "Rajasthan": [
        ("Jaisalmer Desert",      "Rajasthan",       26.9157, 70.9083, 0.30, 18000,  1, 3, 1, 10),
        ("Barmer Arid Zone",      "Rajasthan",       25.7521, 71.3967, 0.28, 16000,  1, 3, 1, 10),
        ("Jodhpur Slum",          "Rajasthan",       26.2389, 73.0243, 0.75, 92000,  2, 3, 1, 8),
        ("Alwar Drought Block",   "Rajasthan",       27.5530, 76.6346, 0.45, 40000,  3, 4, 1, 8),
        ("Jaipur Old City",       "Rajasthan",       26.9124, 75.7873, 0.88, 175000, 3, 4, 1, 7),
        ("Banswara Tribal",       "Rajasthan",       23.5469, 74.4424, 0.30, 20000,  5, 4, 1, 7),
    ],

    "West Bengal": [
        ("Kolkata Slum",          "West Bengal",     22.5726, 88.3639, 0.95, 280000, 8, 3, 8, 3),
        ("Sundarbans Village",    "West Bengal",     21.9497, 88.8988, 0.25, 18000,  9, 3, 9, 3),
        ("Murshidabad Riverside", "West Bengal",     24.1837, 88.2690, 0.55, 65000,  8, 3, 5, 4),
        ("North 24 Parganas",     "West Bengal",     22.8500, 88.5800, 0.75, 110000, 8, 3, 7, 3),
        ("Cooch Behar Border",    "West Bengal",     26.3247, 89.4456, 0.45, 42000,  8, 4, 3, 3),
        ("Bankura Drought Zone",  "West Bengal",     23.2324, 87.0753, 0.40, 35000,  5, 3, 4, 6),
    ],

    "Maharashtra": [
        ("Mumbai Dharavi",        "Maharashtra",     19.0390, 72.8530, 0.98, 320000, 8, 4, 5, 3),
        ("Vidarbha Drought",      "Maharashtra",     20.9013, 77.7523, 0.40, 38000,  3, 4, 1, 9),
        ("Marathwada Arid",       "Maharashtra",     18.4088, 76.5604, 0.35, 28000,  2, 4, 1, 9),
        ("Pune Peri-urban",       "Maharashtra",     18.5204, 73.8567, 0.85, 155000, 6, 4, 2, 4),
        ("Konkan Coastal",        "Maharashtra",     16.9902, 73.3120, 0.55, 52000,  7, 5, 6, 3),
        ("Nandurbar Tribal",      "Maharashtra",     21.3667, 74.2333, 0.28, 20000,  6, 5, 2, 7),
    ],

    "Gujarat": [
        ("Kutch Earthquake Zone", "Gujarat",         23.7337, 69.8597, 0.40, 35000,  2, 10,3, 7),
        ("Ahmedabad Slum",        "Gujarat",         23.0225, 72.5714, 0.90, 195000, 5, 6, 3, 6),
        ("Saurashtra Coastal",    "Gujarat",         21.6366, 69.6010, 0.55, 58000,  6, 6, 7, 6),
        ("Anand Flood Plain",     "Gujarat",         22.5645, 72.9289, 0.65, 72000,  7, 5, 3, 5),
        ("Banaskantha Drought",   "Gujarat",         24.1742, 72.4378, 0.32, 24000,  2, 5, 2, 8),
    ],

    "Tamil Nadu": [
        ("Chennai Slum",          "Tamil Nadu",      13.0827, 80.2707, 0.95, 245000, 7, 3, 8, 4),
        ("Nagapattinam Coastal",  "Tamil Nadu",      10.7672, 79.8449, 0.55, 58000,  7, 3, 9, 5),
        ("Madurai Urban Poor",    "Tamil Nadu",      9.9252,  78.1198, 0.80, 112000, 4, 3, 5, 6),
        ("Vellore Drought",       "Tamil Nadu",      12.9165, 79.1325, 0.55, 60000,  3, 3, 4, 7),
        ("Nilgiris Tribal",       "Tamil Nadu",      11.4064, 76.6932, 0.35, 26000,  6, 4, 4, 4),
        ("Cuddalore Flood",       "Tamil Nadu",      11.7447, 79.7689, 0.60, 68000,  8, 3, 8, 4),
    ],

    "Madhya Pradesh": [
        ("Bhopal Slum",           "Madhya Pradesh",  23.2599, 77.4126, 0.85, 138000, 5, 4, 1, 6),
        ("Bundelkhand Drought",   "Madhya Pradesh",  25.0000, 79.5000, 0.28, 18000,  3, 4, 1, 9),
        ("Rewa Flood Prone",      "Madhya Pradesh",  24.5362, 81.2960, 0.45, 42000,  7, 4, 2, 6),
        ("Shivpuri Rural",        "Madhya Pradesh",  25.4231, 77.6580, 0.35, 28000,  5, 4, 1, 7),
        ("Baiga Tribal Belt",     "Madhya Pradesh",  22.8500, 81.5000, 0.20, 14000,  6, 5, 1, 6),
    ],

    "Kerala": [
        ("Wayanad Landslide",     "Kerala",          11.6854, 76.1320, 0.40, 35000,  7, 5, 5, 2),
        ("Alappuzha Backwaters",  "Kerala",          9.4981,  76.3388, 0.65, 72000,  9, 3, 6, 2),
        ("Idukki Hill Tribe",     "Kerala",          9.9189,  77.1025, 0.35, 26000,  7, 5, 5, 2),
        ("Thrissur Flood Zone",   "Kerala",          10.5276, 76.2144, 0.75, 92000,  8, 3, 5, 2),
        ("Kasaragod Coastal",     "Kerala",          12.4996, 74.9869, 0.60, 62000,  6, 4, 6, 3),
    ],
}

ALL_ZONES_FLAT = [z for zones in INDIA_ZONES.values() for z in zones]


def get_states():
    """Return list of all available states."""
    return ["All India"] + sorted(INDIA_ZONES.keys())


def generate_sample_zones(state="All India", seed=42):
    """Generate realistic vulnerability data for Indian zones filtered by state."""
    random.seed(seed)

    templates = ALL_ZONES_FLAT if state == "All India" else INDIA_ZONES.get(state, ALL_ZONES_FLAT)

    zones = []
    for (name, state_name, lat, lon, urban_factor,
         base_pop, flood_r, eq_r, cyclone_r, drought_r) in templates:

        population     = max(1000, int(random.gauss(base_pop, base_pop * 0.15)))
        elderly_pct    = random.uniform(0.06, 0.18)
        disabled_pct   = random.uniform(0.02, 0.12)
        children_pct   = random.uniform(0.12, 0.30)
        poverty_rate   = min(85, max(5, random.uniform(10, 80) * (1.8 - urban_factor)))
        hospital_dist  = min(50, random.uniform(0.5, 30) / (urban_factor + 0.1))
        flood_score    = max(1, min(10, flood_r + random.uniform(-1, 1)))
        building_qual  = max(1, min(10, urban_factor * 10 - random.uniform(0, 3)))
        literacy_rate  = min(95, max(40, random.uniform(45, 95) * (0.5 + urban_factor * 0.6)))

        elderly_count   = int(population * elderly_pct)
        disabled_count  = int(population * disabled_pct)
        children_count  = int(population * children_pct)
        vulnerable_count = min(population,
            elderly_count + disabled_count + int(population * poverty_rate / 100 * 0.5))

        zones.append({
            "name":                 name,
            "state":                state_name,
            "lat":                  lat + random.uniform(-0.05, 0.05),
            "lon":                  lon + random.uniform(-0.05, 0.05),
            "population":           population,
            "elderly_count":        elderly_count,
            "disabled_count":       disabled_count,
            "children_count":       children_count,
            "vulnerable_count":     vulnerable_count,
            "elderly_pct":          round(elderly_pct * 100, 1),
            "disabled_pct":         round(disabled_pct * 100, 1),
            "poverty_rate":         round(poverty_rate, 1),
            "hospital_distance_km": round(hospital_dist, 1),
            "flood_history_score":  round(flood_score, 1),
            "earthquake_risk":      eq_r,
            "cyclone_risk":         cyclone_r,
            "drought_risk":         drought_r,
            "building_quality":     round(building_qual, 1),
            "literacy_rate":        round(literacy_rate, 1),
            "female_headed_pct":    round(random.uniform(12, 42), 1),
            "urban_factor":         urban_factor,
            "vulnerability_score":  0,
            "risk_level":           "Low",
        })

    return zones
