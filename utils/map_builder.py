"""
Interactive Folium map builder with heatmap + clustered markers.
"""

import folium
from folium.plugins import HeatMap, MarkerCluster, MiniMap
import json


RISK_COLORS = {
    "Critical": "#c62828",
    "High":     "#ff6b35",
    "Medium":   "#ffc107",
    "Low":      "#4caf50",
}

DISASTER_ICONS = {
    "Flood":      "🌊",
    "Earthquake": "🌍",
    "Cyclone":    "🌀",
    "Heatwave":   "🌡️",
    "Landslide":  "⛰️",
}


def build_folium_map(zones, disaster_type="Flood"):
    """Build an interactive Folium map with vulnerability overlays."""
    center_lat = sum(z["lat"] for z in zones) / len(zones)
    center_lon = sum(z["lon"] for z in zones) / len(zones)

    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=11,
        tiles=None,
    )

    # Base tile layers
    folium.TileLayer("CartoDB positron", name="Light Map").add_to(m)
    folium.TileLayer("CartoDB dark_matter", name="Dark Map").add_to(m)
    folium.TileLayer("OpenStreetMap", name="Street Map").add_to(m)

    # MiniMap
    MiniMap(toggle_display=True).add_to(m)

    # ── Heatmap Layer ──────────────────────────────────────────────────────────
    heat_data = [
        [z["lat"], z["lon"], z["vulnerability_score"] / 100]
        for z in zones
    ]
    HeatMap(
        heat_data,
        name="🔥 Vulnerability Heatmap",
        min_opacity=0.3,
        max_zoom=13,
        radius=40,
        blur=25,
        gradient={0.0: "green", 0.4: "yellow", 0.65: "orange", 1.0: "red"},
    ).add_to(m)

    # ── Zone Circles ───────────────────────────────────────────────────────────
    circle_layer = folium.FeatureGroup(name="⭕ Zone Risk Circles")
    for z in zones:
        color = RISK_COLORS[z["risk_level"]]
        radius = max(200, int(z["population"] / 10))

        # Outer glow for critical
        if z["risk_level"] == "Critical":
            folium.Circle(
                location=[z["lat"], z["lon"]],
                radius=radius + 100,
                color=color, fill=True, fill_color=color,
                fill_opacity=0.08, weight=0,
            ).add_to(circle_layer)

        folium.Circle(
            location=[z["lat"], z["lon"]],
            radius=radius,
            color=color, fill=True, fill_color=color,
            fill_opacity=0.35, weight=2,
            popup=folium.Popup(_build_popup(z, disaster_type), max_width=340),
            tooltip=f"{z['name']} | Score: {z['vulnerability_score']:.0f} | {z['risk_level']}",
        ).add_to(circle_layer)

    circle_layer.add_to(m)

    # ── Marker Cluster ─────────────────────────────────────────────────────────
    marker_cluster = MarkerCluster(name="📍 Zone Markers")
    for z in zones:
        color = RISK_COLORS[z["risk_level"]]
        icon = folium.Icon(
            color=_folium_color(z["risk_level"]),
            icon="exclamation-triangle" if z["risk_level"] in ["Critical","High"] else "info-circle",
            prefix="fa",
        )
        folium.Marker(
            location=[z["lat"], z["lon"]],
            icon=icon,
            popup=folium.Popup(_build_popup(z, disaster_type), max_width=340),
            tooltip=f"📍 {z['name']}",
        ).add_to(marker_cluster)
    marker_cluster.add_to(m)

    # ── Layer Control ──────────────────────────────────────────────────────────
    folium.LayerControl(position="topright").add_to(m)

    # ── Legend ─────────────────────────────────────────────────────────────────
    legend_html = f"""
    <div style="position:fixed;bottom:30px;left:30px;z-index:1000;
         background:white;padding:12px 16px;border-radius:10px;
         box-shadow:0 2px 12px rgba(0,0,0,0.15);font-family:sans-serif;font-size:12px">
        <b style="font-size:13px">{DISASTER_ICONS.get(disaster_type,'')} {disaster_type} Vulnerability</b><br><br>
        <span style="color:#c62828">●</span> Critical (≥72)<br>
        <span style="color:#ff6b35">●</span> High (48–71)<br>
        <span style="color:#ffc107">●</span> Medium (24–47)<br>
        <span style="color:#4caf50">●</span> Low (&lt;24)
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))

    return m


def _build_popup(z, disaster_type):
    color = RISK_COLORS[z["risk_level"]]
    icon  = DISASTER_ICONS.get(disaster_type, "⚠️")
    return f"""
    <div style="font-family:sans-serif;width:300px">
        <div style="background:{color};color:white;padding:10px 14px;border-radius:8px 8px 0 0;margin:-1px -1px 0">
            <b style="font-size:14px">{z['name']}</b>
            <span style="float:right;background:rgba(255,255,255,0.25);padding:2px 8px;border-radius:12px;font-size:11px">
                {icon} {z['risk_level']}
            </span>
        </div>
        <div style="padding:12px 14px;border:1px solid #eee;border-top:none;border-radius:0 0 8px 8px">
            <div style="text-align:center;margin-bottom:10px">
                <span style="font-size:2.2rem;font-weight:700;color:{color}">{z['vulnerability_score']:.0f}</span>
                <span style="font-size:0.8rem;color:#888"> / 100</span>
            </div>
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;font-size:12px">
                <div><b>👥 Population</b><br>{int(z['population']):,}</div>
                <div><b>⚠️ Vulnerable</b><br>{int(z['vulnerable_count']):,}</div>
                <div><b>👴 Elderly</b><br>{int(z['elderly_count']):,} ({z['elderly_pct']}%)</div>
                <div><b>♿ Disabled</b><br>{int(z['disabled_count']):,}</div>
                <div><b>💰 Poverty</b><br>{z['poverty_rate']}%</div>
                <div><b>🏥 Hospital</b><br>{z['hospital_distance_km']} km</div>
                <div><b>🌊 Flood Hist.</b><br>{z['flood_history_score']}/10</div>
                <div><b>📚 Literacy</b><br>{z['literacy_rate']}%</div>
            </div>
        </div>
    </div>
    """


def _folium_color(risk_level):
    return {
        "Critical": "red",
        "High":     "orange",
        "Medium":   "beige",
        "Low":      "green",
    }.get(risk_level, "blue")
