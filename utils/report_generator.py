"""
HTML Emergency Report Generator
Produces a printable, professional emergency report for field officers.
"""

from datetime import datetime


RISK_COLORS = {
    "Critical": "#c62828",
    "High":     "#e65100",
    "Medium":   "#f57f17",
    "Low":      "#2e7d32",
}


def generate_report_html(zones, disaster_type, authority_name, zone_filter=None):
    """Generate a complete HTML emergency report."""
    now = datetime.now().strftime("%d %B %Y, %H:%M hrs")

    if zone_filter:
        zones_to_report = [z for z in zones if z["name"] == zone_filter]
        report_scope = f"Zone Report: {zone_filter}"
    else:
        zones_to_report = sorted(zones, key=lambda x: x["vulnerability_score"], reverse=True)
        report_scope = "All Zones — Summary Report"

    total_pop  = sum(z["population"] for z in zones_to_report)
    total_vuln = sum(z["vulnerable_count"] for z in zones_to_report)
    critical_n = sum(1 for z in zones_to_report if z["risk_level"] == "Critical")

    zone_rows = ""
    for i, z in enumerate(zones_to_report, 1):
        color = RISK_COLORS[z["risk_level"]]
        zone_rows += f"""
        <tr>
            <td style="font-weight:600">{i}</td>
            <td>{z['name']}</td>
            <td style="text-align:center">
                <span style="background:{color};color:white;padding:3px 10px;border-radius:12px;font-size:11px;font-weight:600">
                    {z['risk_level']}
                </span>
            </td>
            <td style="text-align:center;font-weight:700;color:{color};font-size:1.1rem">{z['vulnerability_score']:.0f}</td>
            <td style="text-align:center">{int(z['population']):,}</td>
            <td style="text-align:center">{int(z['vulnerable_count']):,}</td>
            <td style="text-align:center">{int(z['elderly_count']):,}</td>
            <td style="text-align:center">{int(z['disabled_count']):,}</td>
            <td style="text-align:center">{z['poverty_rate']:.0f}%</td>
            <td style="text-align:center">{z['hospital_distance_km']:.1f} km</td>
        </tr>
        """

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Emergency Vulnerability Report</title>
<style>
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    body {{ font-family: 'Segoe UI', Arial, sans-serif; color: #333; background: #f5f7fa; }}

    .page {{ max-width: 1100px; margin: 0 auto; padding: 2rem; }}

    .header {{
        background: linear-gradient(135deg, #1a1a2e, #0f3460);
        color: white;
        padding: 2rem 2.5rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }}
    .header-left h1 {{ font-size: 1.8rem; }}
    .header-left p  {{ color: #a8b2d8; margin-top: 0.3rem; font-size: 0.9rem; }}
    .header-right   {{ text-align: right; font-size: 0.85rem; color: #a8b2d8; }}
    .header-right .badge {{
        background: #e94560; color: white;
        padding: 4px 14px; border-radius: 20px;
        font-size: 12px; font-weight: 600; margin-bottom: 6px;
        display: inline-block;
    }}

    .metrics {{
        display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem;
        margin-bottom: 1.5rem;
    }}
    .metric {{
        background: white; border-radius: 10px; padding: 1.2rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.07);
        border-top: 4px solid;
        text-align: center;
    }}
    .metric h3 {{ font-size: 2rem; font-weight: 700; }}
    .metric p  {{ font-size: 0.78rem; color: #888; text-transform: uppercase; margin-top: 4px; }}

    .section-title {{
        font-size: 1.1rem; font-weight: 700; margin: 1.5rem 0 1rem;
        padding-bottom: 0.5rem; border-bottom: 2px solid #e94560;
        color: #1a1a2e;
    }}

    table {{
        width: 100%; border-collapse: collapse;
        background: white; border-radius: 10px;
        overflow: hidden; box-shadow: 0 2px 8px rgba(0,0,0,0.07);
        font-size: 0.85rem;
    }}
    th {{
        background: #1a1a2e; color: white;
        padding: 10px 12px; text-align: center;
        font-weight: 600; font-size: 0.78rem;
        text-transform: uppercase; letter-spacing: 0.5px;
    }}
    td {{ padding: 10px 12px; border-bottom: 1px solid #f0f0f0; }}
    tr:last-child td {{ border-bottom: none; }}
    tr:hover td {{ background: #fafbff; }}

    .disclaimer {{
        background: #fff3e0; border: 1px solid #ffb74d;
        border-radius: 8px; padding: 1rem 1.2rem;
        margin: 1.5rem 0; font-size: 0.82rem; color: #795548;
    }}

    .footer {{
        text-align: center; color: #aaa; font-size: 0.78rem;
        margin-top: 2rem; padding-top: 1rem; border-top: 1px solid #eee;
    }}

    @media print {{
        body {{ background: white; }}
        .page {{ padding: 1rem; }}
        .header {{ border-radius: 0; }}
    }}
</style>
</head>
<body>
<div class="page">

    <div class="header">
        <div class="header-left">
            <h1>🆘 Vulnerable People Finder</h1>
            <p>Emergency Vulnerability Assessment Report</p>
            <p style="margin-top:0.5rem;color:#e94560;font-weight:600">{report_scope}</p>
        </div>
        <div class="header-right">
            <div class="badge">⚠️ {disaster_type.upper()} SCENARIO</div>
            <br>
            <b>{authority_name}</b><br>
            Generated: {now}<br>
            Data Source: Census + OpenData
        </div>
    </div>

    <div class="metrics">
        <div class="metric" style="border-color:#e94560">
            <h3 style="color:#e94560">{total_pop:,}</h3>
            <p>Total Population</p>
        </div>
        <div class="metric" style="border-color:#ff6b35">
            <h3 style="color:#ff6b35">{total_vuln:,}</h3>
            <p>Vulnerable Individuals</p>
        </div>
        <div class="metric" style="border-color:#c62828">
            <h3 style="color:#c62828">{critical_n}</h3>
            <p>Critical Risk Zones</p>
        </div>
        <div class="metric" style="border-color:#2196f3">
            <h3 style="color:#2196f3">{len(zones_to_report)}</h3>
            <p>Zones Assessed</p>
        </div>
    </div>

    <div class="disclaimer">
        ⚠️ <b>For Official Use Only.</b> This report is generated using demographic estimates and open-source data.
        Ground-truth verification is recommended before deployment. Data reflects {disaster_type} disaster scenario weights.
    </div>

    <div class="section-title">📊 Zone Vulnerability Rankings — Evacuation Priority Order</div>
    <table>
        <thead>
            <tr>
                <th>#</th>
                <th style="text-align:left">Zone Name</th>
                <th>Risk Level</th>
                <th>Score /100</th>
                <th>Population</th>
                <th>Vulnerable</th>
                <th>Elderly</th>
                <th>Disabled</th>
                <th>Poverty %</th>
                <th>Hospital</th>
            </tr>
        </thead>
        <tbody>
            {zone_rows}
        </tbody>
    </table>

    <div class="section-title">📌 Key Observations</div>
    <div style="background:white;border-radius:10px;padding:1.5rem;box-shadow:0 2px 8px rgba(0,0,0,0.07)">
        <ul style="padding-left:1.5rem;line-height:2">
            <li>Top priority zone: <b>{zones_to_report[0]['name'] if zones_to_report else 'N/A'}</b> with vulnerability score {zones_to_report[0]['vulnerability_score']:.0f}/100</li>
            <li>Total vulnerable individuals requiring priority evacuation: <b>{total_vuln:,}</b></li>
            <li>Zones classified as Critical: <b>{critical_n}</b> — require immediate resource deployment</li>
            <li>Disaster scenario: <b>{disaster_type}</b> — weights adjusted accordingly</li>
            <li>Generated by: <b>{authority_name}</b></li>
        </ul>
    </div>

    <div class="footer">
        Vulnerable People Finder · Open Source Disaster Management Tool<br>
        Data: OpenStreetMap · WorldPop · Census of India · GADM · NDMA<br>
        Report generated on {now}
    </div>
</div>
</body>
</html>"""

    return html
