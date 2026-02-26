"""
Evacuation Plan AI Engine
Generates rule-based + heuristic evacuation recommendations.
Can be extended with Claude API for richer language generation.
"""


DISASTER_GUIDANCE = {
    "Flood": {
        "primary_threat": "rising water levels and flash floods",
        "key_action": "Move to higher ground immediately",
        "special_needs": "wheelchair-accessible transport for disabled, medical support for elderly",
        "timing": "6-12 hours before flood peak",
    },
    "Earthquake": {
        "primary_threat": "building collapse and aftershocks",
        "key_action": "Exit buildings and move to open ground",
        "special_needs": "search & rescue for trapped individuals, trauma support",
        "timing": "immediate — within 2 hours of event",
    },
    "Cyclone": {
        "primary_threat": "high winds, storm surge, and flying debris",
        "key_action": "Evacuate coastal and low-lying areas to cyclone shelters",
        "special_needs": "strong shelter structures for disabled and elderly",
        "timing": "24-48 hours before landfall",
    },
    "Heatwave": {
        "primary_threat": "heat stroke, dehydration, and cardiac events",
        "key_action": "Move vulnerable people to air-conditioned or cool shelter",
        "special_needs": "IV hydration stations, heart monitoring for elderly",
        "timing": "when temperature exceeds 42°C / heat index critical",
    },
    "Landslide": {
        "primary_threat": "debris flow and slope collapse",
        "key_action": "Evacuate hillside and valley communities immediately",
        "special_needs": "helicopter/rope rescue for remote hill communities",
        "timing": "during or after heavy rainfall on slopes",
    },
}

HINDI_TEMPLATES = {
    "Critical": "⚠️ आपातकालीन सूचना: {name} क्षेत्र के सभी निवासियों को तुरंत निकासी केंद्र जाना है। बुजुर्ग और दिव्यांग व्यक्ति सहायता के लिए 1077 पर कॉल करें।",
    "High":     "⚠️ सूचना: {name} में {disaster} का खतरा है। कृपया सुरक्षित स्थान पर जाएं। जरूरी सामान साथ लें।",
    "Medium":   "📢 सावधानी: {name} क्षेत्र में {disaster} की संभावना है। तैयार रहें और अधिकारियों के निर्देशों का पालन करें।",
    "Low":      "ℹ️ जानकारी: {name} में सतर्कता बरतें। आपातकालीन नंबर 1077 याद रखें।",
}

REGIONAL_TEMPLATES = {
    "Critical": "⚠️ அவசர அறிவிப்பு: {name} பகுதி மக்கள் உடனடியாக வெளியேறவும். முதியோர் மற்றும் மாற்றுத்திறனாளிகளுக்கு 1077 ஐ அழைக்கவும்.",
    "High":     "⚠️ {name} பகுதியில் {disaster} அபாயம் உள்ளது. பாதுகாப்பான இடத்திற்கு செல்லவும்.",
    "Medium":   "📢 {name} பகுதியில் எச்சரிக்கையாக இருங்கள். அதிகாரிகளின் அறிவிப்புகளை கவனியுங்கள்.",
    "Low":      "ℹ️ {name} — விழிப்புணர்வுடன் இருங்கள். 1077 நினைவில் வைக்கவும்.",
}


def generate_evacuation_plan(zone, disaster_type):
    """
    Generate a structured evacuation action plan for a zone.
    """
    guidance = DISASTER_GUIDANCE.get(disaster_type, DISASTER_GUIDANCE["Flood"])
    risk = zone["risk_level"]
    pop  = int(zone["population"])
    vuln = int(zone["vulnerable_count"])
    elderly = int(zone["elderly_count"])
    disabled = int(zone["disabled_count"])
    hospital_km = zone["hospital_distance_km"]
    name = zone["name"]

    # Priority classification
    priority_map = {
        "Critical": "PRIORITY 1 — IMMEDIATE EVACUATION",
        "High":     "PRIORITY 2 — URGENT EVACUATION",
        "Medium":   "PRIORITY 3 — PLANNED EVACUATION",
        "Low":      "PRIORITY 4 — STANDBY / MONITOR",
    }
    priority = priority_map[risk]

    # Summary
    summary = (
        f"{name} has {vuln:,} vulnerable people ({zone['vulnerability_score']:.0f}/100 risk score) "
        f"facing {guidance['primary_threat']}. "
        f"Nearest medical facility is {hospital_km:.1f} km away. "
        f"Action: {guidance['key_action']}."
    )

    # Steps
    steps = _build_steps(zone, disaster_type, guidance, risk)

    # Resource calculation
    resources = _calculate_resources(zone, disaster_type)

    # Broadcast message
    broadcast = (
        f"EMERGENCY ALERT — {disaster_type.upper()} WARNING\n"
        f"Zone: {name}\n"
        f"Risk Level: {risk}\n"
        f"Action Required: {guidance['key_action']}.\n"
        f"Special assistance for {elderly} elderly and {disabled} disabled persons available.\n"
        f"Helpline: 1077 | Nearest Shelter: {_nearest_shelter(zone)}\n"
        f"DO NOT IGNORE THIS MESSAGE."
    )

    # Multilingual alerts
    alerts = {
        "hindi":    HINDI_TEMPLATES[risk].format(name=name, disaster=disaster_type),
        "regional": REGIONAL_TEMPLATES[risk].format(name=name, disaster=disaster_type),
    }

    return {
        "priority":          priority,
        "summary":           summary,
        "steps":             steps,
        "resources":         resources,
        "broadcast_message": broadcast,
        "alerts":            alerts,
    }


def _build_steps(zone, disaster_type, guidance, risk):
    elderly  = int(zone["elderly_count"])
    disabled = int(zone["disabled_count"])
    children = int(zone.get("children_count", 0))
    hospital = zone["hospital_distance_km"]
    name     = zone["name"]

    steps = [
        f"📢 <b>Alert</b>: Broadcast emergency alert to all {int(zone['population']):,} residents of {name} via loudspeaker, SMS, and community volunteers.",
        f"♿ <b>Special Needs First</b>: Mobilize {max(1, disabled//10)} accessible vehicles for {disabled} disabled persons. Contact local NGOs for additional support.",
        f"👴 <b>Elderly Evacuation</b>: Deploy {max(1, elderly//20)} medical staff to assist {elderly} elderly residents. Prioritize bedridden and chronically ill.",
        f"👶 <b>Children</b>: Ensure {children} children under 5 are evacuated with caregivers. Set up child-friendly spaces at shelter.",
        f"🏥 <b>Medical Prep</b>: Pre-position medical teams at nearest facility ({hospital:.1f} km away). Prepare for trauma and chronic condition management.",
        f"🚛 <b>General Evacuation</b>: Begin systematic evacuation of remaining {int(zone['population'] - zone['vulnerable_count']):,} residents using designated routes.",
        f"✅ <b>Verify & Document</b>: Account for all residents using household registers. Report any missing persons to control room immediately.",
    ]

    if disaster_type == "Flood":
        steps.insert(2, "🌊 <b>High Ground Route</b>: Mark and communicate safe routes to elevated areas. Avoid all low-lying roads.")
    elif disaster_type == "Earthquake":
        steps.insert(1, "🏗️ <b>Structural Check</b>: Do not re-enter damaged buildings. Beware of aftershocks during evacuation.")
    elif disaster_type == "Heatwave":
        steps.insert(2, "💧 <b>Hydration Points</b>: Set up ORS and water distribution at 500m intervals along evacuation route.")

    return steps


def _calculate_resources(zone, disaster_type):
    pop  = zone["population"]
    vuln = zone["vulnerable_count"]
    elderly = zone["elderly_count"]
    disabled = zone["disabled_count"]

    ambulances   = max(2, int(elderly / 30) + int(disabled / 20))
    buses        = max(3, int(pop / 50))
    shelter_beds = max(100, int(pop * 1.1))  # 10% buffer

    # Heatwave needs more medical
    if disaster_type == "Heatwave":
        ambulances = int(ambulances * 1.5)

    return {
        "ambulances":   ambulances,
        "buses":        buses,
        "shelter_beds": shelter_beds,
    }


def _nearest_shelter(zone):
    shelters = [
        "Government School Ground (2.1 km)",
        "Community Hall Block B (1.4 km)",
        "District Stadium (3.2 km)",
        "Panchayat Office Ground (0.9 km)",
    ]
    import hashlib
    idx = int(hashlib.md5(zone["name"].encode()).hexdigest(), 16) % len(shelters)
    return shelters[idx]
