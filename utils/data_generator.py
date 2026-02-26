"""
Sample zone data generator — simulates census + geographic data.
In production: replace with real WorldPop / Census API calls.
"""

import random
import math


ZONE_TEMPLATES = [
    # (name, base_lat, base_lon, urban_factor)
    ("Riverside Slum Cluster",       20.25, 85.84, 0.9),
    ("Old City Ward 7",              20.30, 85.82, 0.8),
    ("Coastal Fishing Village",      20.18, 85.90, 0.7),
    ("Hill Tribal Settlement",       20.35, 85.78, 0.6),
    ("Flood Plain Colony",           20.22, 85.87, 0.95),
    ("Industrial Workers Quarter",   20.28, 85.79, 0.85),
    ("Rural Hamlet North",           20.40, 85.75, 0.4),
    ("Market District East",         20.27, 85.83, 0.75),
    ("Mangrove Fringe Village",      20.15, 85.92, 0.65),
    ("Low-Lying Suburban Block",     20.32, 85.80, 0.88),
    ("Resettlement Colony A",        20.23, 85.85, 0.92),
    ("Mining Area Township",         20.38, 85.76, 0.7),
    ("Riverside Extension",          20.20, 85.88, 0.9),
    ("Old Town Heritage Zone",       20.31, 85.82, 0.72),
    ("Periurban Migrant Camp",       20.26, 85.86, 0.95),
    ("Agricultural Zone South",      20.16, 85.91, 0.35),
    ("SC/ST Hamlet Block",           20.42, 85.73, 0.5),
    ("Waterfront Squatter Zone",     20.21, 85.89, 0.97),
    ("Rail Colony Settlement",       20.29, 85.81, 0.8),
    ("Forest Fringe Village",        20.44, 85.71, 0.45),
]


def generate_sample_zones(seed=42):
    """Generate realistic synthetic vulnerability data for zones."""
    random.seed(seed)
    zones = []

    for name, lat, lon, urban_factor in ZONE_TEMPLATES:
        population = int(random.gauss(8000 * urban_factor, 2000))
        population = max(500, population)

        elderly_pct    = random.uniform(0.08, 0.28)
        disabled_pct   = random.uniform(0.04, 0.18)
        children_pct   = random.uniform(0.10, 0.25)
        poverty_rate   = random.uniform(15, 75) * (2 - urban_factor)
        poverty_rate   = min(90, poverty_rate)

        hospital_dist  = random.uniform(0.5, 25) / urban_factor
        flood_score    = random.uniform(1, 10)
        building_quality = random.uniform(1, 10)  # 10 = best
        literacy_rate  = random.uniform(40, 95)
        female_headed  = random.uniform(10, 45)  # % female-headed households

        elderly_count   = int(population * elderly_pct)
        disabled_count  = int(population * disabled_pct)
        children_count  = int(population * children_pct)
        vulnerable_count = min(population, elderly_count + disabled_count + int(population * poverty_rate / 100 * 0.4))

        zones.append({
            "name":                 name,
            "lat":                  lat + random.uniform(-0.01, 0.01),
            "lon":                  lon + random.uniform(-0.01, 0.01),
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
            "building_quality":     round(building_quality, 1),
            "literacy_rate":        round(literacy_rate, 1),
            "female_headed_pct":    round(female_headed, 1),
            "urban_factor":         urban_factor,
            # Defaults — will be overwritten by vulnerability engine
            "vulnerability_score":  0,
            "risk_level":           "Low",
        })

    return zones
