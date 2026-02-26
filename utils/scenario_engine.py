"""
What-If Disaster Scenario Simulator
Simulates impact of a disaster event on vulnerable populations.
"""

import math
import random


SEVERITY_MULTIPLIERS = {
    "Minor":        0.25,
    "Moderate":     0.50,
    "Severe":       0.75,
    "Catastrophic": 1.00,
}

EVACUATION_HOURS = {
    "Minor":        72,
    "Moderate":     48,
    "Severe":       24,
    "Catastrophic": 12,
}


def _haversine_km(lat1, lon1, lat2, lon2):
    """Calculate distance in km between two lat/lon points."""
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))


def run_scenario(zones, epicenter_name, radius_km, severity, disaster_type):
    """
    Run a disaster simulation from a given epicenter zone.
    Returns affected zones, population at risk, and resource estimates.
    """
    epic_zone = next((z for z in zones if z["name"] == epicenter_name), zones[0])
    sev_mult  = SEVERITY_MULTIPLIERS[severity]

    affected_zones = []
    for z in zones:
        dist = _haversine_km(epic_zone["lat"], epic_zone["lon"], z["lat"], z["lon"])
        if dist <= radius_km:
            # overlap decreases with distance
            overlap = max(0.1, 1.0 - (dist / radius_km) ** 0.7)
            overlap *= sev_mult

            affected_zones.append({
                "name":            z["name"],
                "risk_level":      z["risk_level"],
                "distance_km":     round(dist, 1),
                "overlap_pct":     round(overlap * 100, 1),
                "vulnerable_count": int(z["vulnerable_count"] * overlap),
                "population":      int(z["population"] * overlap),
            })

    affected_zones.sort(key=lambda x: x["overlap_pct"], reverse=True)

    total_at_risk      = sum(z["population"] for z in affected_zones)
    total_vulnerable   = sum(z["vulnerable_count"] for z in affected_zones)
    critical_evacuees  = sum(z["vulnerable_count"] for z in affected_zones
                             if z["risk_level"] in ["Critical", "High"])

    # Resource estimates
    ambulances_needed  = max(5,  int(total_vulnerable / 25))
    buses_needed       = max(10, int(total_at_risk / 45))
    doctors_needed     = max(8,  int(total_vulnerable / 80))
    shelter_needed     = max(200, int(total_at_risk * 1.15))

    # Simulated available resources (always less than needed for realism)
    resource_availability = {
        "Minor": 0.90, "Moderate": 0.70, "Severe": 0.50, "Catastrophic": 0.30
    }[severity]

    return {
        "zones_affected":       len(affected_zones),
        "total_at_risk":        total_at_risk,
        "total_vulnerable":     total_vulnerable,
        "critical_evacuees":    critical_evacuees,
        "evacuation_hours":     EVACUATION_HOURS[severity],
        "affected_zones":       affected_zones,
        "resources_required":   [ambulances_needed, buses_needed, doctors_needed, shelter_needed],
        "resources_available":  [
            int(ambulances_needed * resource_availability),
            int(buses_needed * resource_availability),
            int(doctors_needed * resource_availability),
            int(shelter_needed * resource_availability),
        ],
    }
