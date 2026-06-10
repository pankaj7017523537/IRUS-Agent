"""
================================================
IRUS PRODUCTS - COMPLETE PRODUCT DATABASE
================================================
Saare products yahan hain with:
- Product details
- Target organization mapping
- Message templates
================================================
"""

# ══════════════════════════════════════════════
# ALL PRODUCTS - MEDICAL + DEFENCE
# ══════════════════════════════════════════════

PRODUCTS = {

    # ────────────────────────────────────────
    # MEDICAL PRODUCTS
    # ────────────────────────────────────────

    "Advanced Cancer Detection Vehicle": {
        "domain": "Medical",
        "short": "Mobile cancer screening unit with mammography, MRI, ultrasound & biopsy.",
        "pitch": "Bring life-saving cancer screenings directly to communities — no hospital visit needed.",
        "targets": ["cancer_hospital", "multispecialty", "govt_hospital", "ngo", "trust_hospital"],
        "keywords": ["cancer", "oncology", "screening", "mammography"],
    },

    "Dental Van": {
        "domain": "Medical",
        "short": "Mobile dental clinic on TATA 1109 — fully equipped for schools, corporates & rural areas.",
        "pitch": "Take dental care directly to patients — schools, campuses, and villages.",
        "targets": ["dental_clinic", "dental_college", "multispecialty", "school", "corporate"],
        "keywords": ["dental", "dentist", "teeth", "smile", "orthodon"],
    },

    "Blood Collection Van": {
        "domain": "Medical",
        "short": "Mobile blood collection unit with on-board refrigeration and real-time data monitoring.",
        "pitch": "Run blood donation drives anywhere — urban or rural, with full hygiene standards.",
        "targets": ["multispecialty", "blood_bank", "govt_hospital", "ngo", "trust_hospital", "diagnostic"],
        "keywords": ["blood", "bank", "donation", "collection"],
    },

    "Mobile X-Ray Van": {
        "domain": "Medical",
        "short": "Advanced digital X-ray van with telemedicine for remote specialist consultation.",
        "pitch": "Crystal-clear imaging anywhere — remote areas, camps, or community outreach.",
        "targets": ["multispecialty", "eye_hospital", "govt_hospital", "diagnostic", "ngo", "trust_hospital"],
        "keywords": ["xray", "x-ray", "imaging", "radiology", "scan"],
    },

    "Advanced Life Support (ALS) Ambulance": {
        "domain": "Medical",
        "short": "ICU-level ambulance with ventilators, monitors, defibrillators, GPS and two-way comms.",
        "pitch": "ICU on wheels — your patients get the best care from pickup to hospital.",
        "targets": ["multispecialty", "cardiac_hospital", "trauma_centre", "govt_hospital", "trust_hospital"],
        "keywords": ["ambulance", "emergency", "icu", "critical", "trauma"],
    },

    "Maruti Suzuki Eeco Ambulance": {
        "domain": "Medical",
        "short": "Compact all-terrain ambulance with basic life support and customizable layout.",
        "pitch": "Reach every corner — compact, affordable, and reliable for all terrains.",
        "targets": ["small_clinic", "ngo", "rural_hospital", "trust_hospital", "govt_hospital"],
        "keywords": ["ambulance", "basic", "compact", "rural"],
    },

    "Basic Life Support (BLS) Ambulance": {
        "domain": "Medical",
        "short": "Oxygen, first aid, GPS, stretcher — essential life support ambulance.",
        "pitch": "Essential emergency response — reliable and ready for every situation.",
        "targets": ["multispecialty", "small_clinic", "school", "corporate", "ngo"],
        "keywords": ["ambulance", "first aid", "oxygen", "bls"],
    },

    "Telemedicine Portal": {
        "domain": "Medical",
        "short": "Role-based telemedicine platform for hospitals, doctors, health officers & patients.",
        "pitch": "Connect patients to top doctors remotely — consultations, prescriptions, records all-in-one.",
        "targets": ["multispecialty", "eye_hospital", "dental_clinic", "rural_hospital", "ngo", "diagnostic", "govt_hospital"],
        "keywords": ["telemedicine", "virtual", "digital", "portal", "health"],
    },

    "Holistic Healing Travel": {
        "domain": "Medical",
        "short": "Medical caravan with telemedicine, AC, solar panels, beds — for healing travel.",
        "pitch": "Travel and heal — luxury caravan with 24/7 telemedicine and full comfort.",
        "targets": ["wellness_centre", "ngo", "trust_hospital", "rural_hospital", "govt_hospital"],
        "keywords": ["caravan", "wellness", "travel", "healing", "holistic"],
    },

    "Nutrify India Now 2.0": {
        "domain": "Medical",
        "short": "ICMR-NIN health app — activity tracking, BMI, nutrition, sleep, smartwatch integration.",
        "pitch": "Complete health management app — built with ICMR-NIN for real results.",
        "targets": ["wellness_centre", "corporate", "school", "multispecialty", "diagnostic"],
        "keywords": ["nutrition", "fitness", "health app", "wellness", "diet"],
    },

    "AI Skin Care Application": {
        "domain": "Medical",
        "short": "AI skin analysis app — upload photo, get diagnosis, treatment & doctor recommendation.",
        "pitch": "AI-powered skin health — instant analysis, treatment suggestions, direct doctor connect.",
        "targets": ["dermatology", "multispecialty", "wellness_centre", "diagnostic"],
        "keywords": ["skin", "derma", "skincare", "beauty", "cosmet"],
    },

    "AR/VR-Based Nursing Simulator": {
        "domain": "Medical",
        "short": "Immersive VR training for nurses — patient care, procedures, real-time feedback.",
        "pitch": "Train nurses in a risk-free virtual environment — real skills, zero risk.",
        "targets": ["nursing_college", "medical_college", "multispecialty", "govt_hospital"],
        "keywords": ["nursing", "training", "simulator", "medical college", "vr"],
    },

    "AR/VR-Based Dental Simulators": {
        "domain": "Medical",
        "short": "VR dental training — fillings, extractions, root canals with 3D models & real-time feedback.",
        "pitch": "Master dental procedures in VR before touching a real patient.",
        "targets": ["dental_college", "dental_clinic", "multispecialty"],
        "keywords": ["dental college", "dental training", "vr dental", "simulator"],
    },

    # ────────────────────────────────────────
    # DEFENCE PRODUCTS
    # ────────────────────────────────────────

    "LOGISTICS | MULTI ROLE DRONE (LMRD)": {
        "domain": "Defence",
        "short": "Cooperative drones for medical supply, surveillance, tear gas, and autonomous navigation.",
        "pitch": "One drone platform — logistics, surveillance, and riot control all-in-one.",
        "targets": ["army", "paramilitary", "police", "border_security", "navy", "air_force"],
        "keywords": ["drone", "logistics", "supply", "surveillance", "military"],
    },

    "LOITERING MUNITION DRONE (LMD)": {
        "domain": "Defence",
        "short": "Riot control and autonomous strike drone — targeted impact and suicide mission capable.",
        "pitch": "Precision strike capability — autonomous, fast, and target-specific.",
        "targets": ["army", "paramilitary", "border_security", "air_force"],
        "keywords": ["munition", "strike", "autonomous", "loitering"],
    },

    "INTERCEPTOR ANTI DRONES": {
        "domain": "Defence",
        "short": "Counter-drone system — intercepts rogue drones with kinetic strikes and decoys.",
        "pitch": "Neutralize rogue drones before they become a threat.",
        "targets": ["army", "air_force", "airport_security", "vip_security", "border_security"],
        "keywords": ["anti drone", "counter drone", "intercept", "rogue"],
    },

    "ROOM INTERVENTION POCKET DRONE (RIPD)": {
        "domain": "Defence",
        "short": "Compact FPV drone for GPS-denied indoor environments — reconnaissance and kinetic strikes.",
        "pitch": "Eyes inside any room — even GPS-denied. Compact, agile, lethal.",
        "targets": ["army", "paramilitary", "police", "swat", "nsg"],
        "keywords": ["indoor", "fpv", "pocket", "room", "reconnaissance"],
    },

    "MULTI ROLE DRONE": {
        "domain": "Defence",
        "short": "Multi-mission cooperative drones — complex mission execution in high-risk environments.",
        "pitch": "Dominate high-risk environments with precision, intelligence and coordination.",
        "targets": ["army", "paramilitary", "navy", "air_force", "border_security"],
        "keywords": ["multi role", "mission", "cooperative", "precision"],
    },

    "SWARM DRONES": {
        "domain": "Defence",
        "short": "Intelligent drone network — coordinated autonomous operation, real-time communication, large area coverage.",
        "pitch": "Hundreds of drones, one mission — coordinated, adaptive, unstoppable.",
        "targets": ["army", "air_force", "border_security", "navy"],
        "keywords": ["swarm", "network", "coordinated", "large area"],
    },

    "ROOM INTERVENTION ROBOT (RIR)": {
        "domain": "Defence",
        "short": "All-terrain reconnaissance robot — mine detection, explosive ordnance, cover fire support.",
        "pitch": "Send the robot in first — mine detection, recon, and cover fire in hostile zones.",
        "targets": ["army", "paramilitary", "bomb_disposal", "border_security"],
        "keywords": ["robot", "mine", "explosive", "ordnance", "recon"],
    },

    "SURVEILLANCE EVACUATION ARMED ROBOT (SEAR)": {
        "domain": "Defence",
        "short": "Heavy unmanned rescue robot — casualty evacuation, drone platform, road clearance.",
        "pitch": "Rescue under fire — evacuate casualties without risking soldiers.",
        "targets": ["army", "paramilitary", "disaster_response", "border_security"],
        "keywords": ["evacuation", "rescue", "armed robot", "unmanned"],
    },

    "AI ENABLED DRONE TRACKING SYSTEM": {
        "domain": "Defence",
        "short": "Multi-sensor anti-drone AI — radar, RF, EO/IR, 360-degree tracking, soft/hard kill.",
        "pitch": "Detect, classify, neutralize — complete anti-drone perimeter protection.",
        "targets": ["army", "air_force", "airport_security", "vip_security", "border_security", "navy"],
        "keywords": ["tracking", "anti drone", "ai", "radar", "perimeter"],
    },

    "C3i - COMMAND CONTROL COMMUNICATE": {
        "domain": "Defence",
        "short": "AI evidence management — face search, time-logged data, video recording, pattern recognition.",
        "pitch": "Total situational awareness — AI-powered command, control, and communication.",
        "targets": ["army", "police", "paramilitary", "smart_city", "border_security"],
        "keywords": ["command", "control", "communicate", "c3i", "evidence"],
    },

    "TELEOPERATED TURRET": {
        "domain": "Defence",
        "short": "Remote surveillance turret — pan/tilt/zoom, thermal imaging, NLOS communication.",
        "pitch": "Guard perimeters remotely — zero casualties, full coverage.",
        "targets": ["army", "border_security", "paramilitary", "air_force", "navy"],
        "keywords": ["turret", "remote", "surveillance", "thermal", "border"],
    },

    "RIOT CONTROL COMMAND VEHICLE (RCCV)": {
        "domain": "Defence",
        "short": "Riot management vehicle — hydraulic shovel, irritant gas, omni turret, drone system.",
        "pitch": "Control any riot situation — safely, decisively, from inside the vehicle.",
        "targets": ["police", "paramilitary", "state_police", "central_police"],
        "keywords": ["riot", "crowd control", "police", "paramilitary"],
    },

    "NATIONAL DISASTER RESCUE VEHICLE (NDRV)": {
        "domain": "Defence",
        "short": "Rapid disaster response — thermal cameras, hydraulic rescue tools, medical support, satellite comms.",
        "pitch": "First at the scene, fully equipped — for earthquakes, floods, and industrial disasters.",
        "targets": ["ndrf", "sdrf", "disaster_management", "army", "paramilitary"],
        "keywords": ["disaster", "rescue", "ndrf", "flood", "earthquake"],
    },

    "CHEMICAL BIOLOGICAL RADIOLOGICAL NUCLEAR VEHICLE (CBRN)": {
        "domain": "Defence",
        "short": "CBRN detection, decontamination, and emergency response vehicle.",
        "pitch": "Detect and neutralize chemical, biological, radiological, and nuclear threats.",
        "targets": ["army", "paramilitary", "disaster_management", "border_security", "ndrf"],
        "keywords": ["cbrn", "chemical", "biological", "nuclear", "radiological"],
    },

    "COMMAND CENTER VEHICLE (CCV)": {
        "domain": "Defence",
        "short": "Mobile HQ — satellite comms, live surveillance, tactical planning, drone control.",
        "pitch": "Your headquarters goes wherever the mission does.",
        "targets": ["army", "paramilitary", "police", "border_security", "navy"],
        "keywords": ["command", "center", "mobile hq", "tactical", "satellite"],
    },

    "WEAPON LOADING TROLLEY (WLT)": {
        "domain": "Defence",
        "short": "Precision weapon handling trolley — 250kg-2000kg, hydraulic/electric, aerospace-grade.",
        "pitch": "Safe, precise, and fast armament loading — engineered for the toughest conditions.",
        "targets": ["air_force", "navy", "army", "defence_psu"],
        "keywords": ["weapon", "loading", "trolley", "armament", "aircraft"],
    },

    "EXPANSION BASED PORTA CABINS": {
        "domain": "Defence",
        "short": "Rapid deployment expandable cabins — 2-3x transport size, modular, utilities integrated.",
        "pitch": "Set up a base anywhere in hours — expandable, connected, fully equipped.",
        "targets": ["army", "paramilitary", "border_security", "ndrf", "disaster_management"],
        "keywords": ["porta cabin", "base camp", "deployment", "modular"],
    },

    "MOBILE ANTI DRONE | DRONE LAUNCH VEHICLE": {
        "domain": "Defence",
        "short": "Mobile airspace security — RF scanners, AI recognition, GPS spoofing, directed energy.",
        "pitch": "Mobile anti-drone command on 4x4 — secure any airspace, anywhere.",
        "targets": ["army", "air_force", "border_security", "vip_security", "airport_security"],
        "keywords": ["anti drone", "mobile", "airspace", "launch", "jammer"],
    },

    "Perimeter Security System (PSS)": {
        "domain": "Defence",
        "short": "AI perimeter monitoring — aerial surveillance, real-time dashboard, suspicious activity detection.",
        "pitch": "Know everything happening at your perimeter — 24/7, AI-powered.",
        "targets": ["army", "border_security", "airport_security", "smart_city", "vip_security"],
        "keywords": ["perimeter", "security", "surveillance", "monitoring"],
    },

    "Smart BP Jacket | IECS (SBPJ)": {
        "domain": "Defence",
        "short": "Bulletproof jacket with biometric monitoring — health tracking, climate control, location.",
        "pitch": "Protect the soldier and monitor their health — simultaneously.",
        "targets": ["army", "paramilitary", "border_security", "police", "nsg"],
        "keywords": ["jacket", "bulletproof", "biometric", "wearable", "soldier"],
    },

    "PARACHUTE SIMULATOR": {
        "domain": "Defence",
        "short": "Immersive parachute training — free fall, canopy deployment, emergency scenarios.",
        "pitch": "Train paratroopers safely — realistic, immersive, zero risk.",
        "targets": ["air_force", "army", "para_sf", "nsg"],
        "keywords": ["parachute", "para", "jump", "training", "simulator"],
    },

    "RADAR SIMULATOR": {
        "domain": "Defence",
        "short": "AI-enabled radar, IFF, and weapon system training simulator.",
        "pitch": "Master radar and weapon systems before going live — AI-powered training.",
        "targets": ["air_force", "navy", "army", "defence_psu"],
        "keywords": ["radar", "iff", "weapon system", "simulator"],
    },

    "COMBAT SIMULATOR": {
        "domain": "Defence",
        "short": "Military combat simulator — decision making, teamwork, instructor feedback.",
        "pitch": "Build faster decisions and better teamwork — before the real battlefield.",
        "targets": ["army", "paramilitary", "nsg", "para_sf", "police"],
        "keywords": ["combat", "training", "military", "decision", "team"],
    },

    "RADIO SIMULATOR": {
        "domain": "Defence",
        "short": "Multi-user radio simulation — real-time voice, frequency tuning, interference effects.",
        "pitch": "Train for real-world communication — every frequency, every scenario.",
        "targets": ["army", "paramilitary", "air_force", "navy", "police"],
        "keywords": ["radio", "communication", "frequency", "simulator"],
    },

    "DRONE SIMULATOR": {
        "domain": "Defence",
        "short": "VR drone training — flight physics, mission planning, weather/terrain simulation.",
        "pitch": "Fly missions in VR first — real skills, zero crashes.",
        "targets": ["army", "air_force", "navy", "border_security", "paramilitary"],
        "keywords": ["drone", "simulator", "vr", "flight", "training"],
    },

    "INDIGENISATION": {
        "domain": "Defence",
        "short": "Make-in-India joint collaboration — software, prototyping, contract manufacturing.",
        "pitch": "Partner with us for indigenisation — rapid prototyping to mass production.",
        "targets": ["defence_psu", "army", "drdo", "hal", "ordnance_factory"],
        "keywords": ["indigenisation", "make in india", "prototype", "manufacturing"],
    },

    "AR ENABLED MAINTENANCE (AREM)": {
        "domain": "Defence",
        "short": "AR maintenance tool — voice guidance, digital records, AI tech support.",
        "pitch": "Fix faster with AR guidance — voice, visual, AI-powered maintenance support.",
        "targets": ["army", "air_force", "navy", "defence_psu", "paramilitary"],
        "keywords": ["maintenance", "ar", "augmented reality", "repair", "technical"],
    },
}

# ══════════════════════════════════════════════
# ORGANIZATION TYPE MAPPING
# Hospital/Org type → Relevant products
# ══════════════════════════════════════════════

ORG_PRODUCT_MAP = {

    # ── MEDICAL ORGANIZATIONS ────────────────
    "eye_hospital": [
        "Mobile X-Ray Van",
        "Telemedicine Portal",
        "AR/VR-Based Nursing Simulator",
        "Advanced Life Support (ALS) Ambulance",
        "Maruti Suzuki Eeco Ambulance",
    ],
    "dental_clinic": [
        "Dental Van",
        "AR/VR-Based Dental Simulators",
        "Telemedicine Portal",
        "Basic Life Support (BLS) Ambulance",
    ],
    "dental_college": [
        "AR/VR-Based Dental Simulators",
        "Dental Van",
        "Telemedicine Portal",
    ],
    "cancer_hospital": [
        "Advanced Cancer Detection Vehicle",
        "Mobile X-Ray Van",
        "Telemedicine Portal",
        "Advanced Life Support (ALS) Ambulance",
        "Blood Collection Van",
    ],
    "multispecialty": [
        "Advanced Cancer Detection Vehicle",
        "Blood Collection Van",
        "Mobile X-Ray Van",
        "Advanced Life Support (ALS) Ambulance",
        "Basic Life Support (BLS) Ambulance",
        "Telemedicine Portal",
        "AR/VR-Based Nursing Simulator",
        "Holistic Healing Travel",
    ],
    "diagnostic": [
        "Mobile X-Ray Van",
        "Blood Collection Van",
        "Telemedicine Portal",
        "Nutrify India Now 2.0",
    ],
    "govt_hospital": [
        "Advanced Cancer Detection Vehicle",
        "Blood Collection Van",
        "Mobile X-Ray Van",
        "Advanced Life Support (ALS) Ambulance",
        "Basic Life Support (BLS) Ambulance",
        "Telemedicine Portal",
        "Holistic Healing Travel",
        "AR/VR-Based Nursing Simulator",
    ],
    "nursing_college": [
        "AR/VR-Based Nursing Simulator",
        "Telemedicine Portal",
        "Basic Life Support (BLS) Ambulance",
    ],
    "medical_college": [
        "AR/VR-Based Nursing Simulator",
        "AR/VR-Based Dental Simulators",
        "Telemedicine Portal",
        "Mobile X-Ray Van",
    ],
    "rural_hospital": [
        "Holistic Healing Travel",
        "Telemedicine Portal",
        "Maruti Suzuki Eeco Ambulance",
        "Basic Life Support (BLS) Ambulance",
        "Blood Collection Van",
        "Mobile X-Ray Van",
    ],
    "wellness_centre": [
        "Holistic Healing Travel",
        "Nutrify India Now 2.0",
        "AI Skin Care Application",
        "Telemedicine Portal",
    ],
    "dermatology": [
        "AI Skin Care Application",
        "Telemedicine Portal",
        "Mobile X-Ray Van",
    ],
    "ngo": [
        "Holistic Healing Travel",
        "Telemedicine Portal",
        "Blood Collection Van",
        "Mobile X-Ray Van",
        "Maruti Suzuki Eeco Ambulance",
        "Basic Life Support (BLS) Ambulance",
    ],
    "trust_hospital": [
        "Advanced Cancer Detection Vehicle",
        "Blood Collection Van",
        "Telemedicine Portal",
        "Mobile X-Ray Van",
        "Holistic Healing Travel",
    ],
    "corporate": [
        "Telemedicine Portal",
        "Nutrify India Now 2.0",
        "Basic Life Support (BLS) Ambulance",
        "AI Skin Care Application",
    ],
    "school": [
        "Dental Van",
        "Basic Life Support (BLS) Ambulance",
        "Nutrify India Now 2.0",
    ],

    # ── DEFENCE ORGANIZATIONS ────────────────
    "army": [
        "LOGISTICS | MULTI ROLE DRONE (LMRD)",
        "MULTI ROLE DRONE",
        "SWARM DRONES",
        "ROOM INTERVENTION ROBOT (RIR)",
        "SURVEILLANCE EVACUATION ARMED ROBOT (SEAR)",
        "COMMAND CENTER VEHICLE (CCV)",
        "COMBAT SIMULATOR",
        "CBRN Vehicle",
        "Smart BP Jacket | IECS (SBPJ)",
        "EXPANSION BASED PORTA CABINS",
    ],
    "paramilitary": [
        "LOGISTICS | MULTI ROLE DRONE (LMRD)",
        "RIOT CONTROL COMMAND VEHICLE (RCCV)",
        "ROOM INTERVENTION POCKET DRONE (RIPD)",
        "Smart BP Jacket | IECS (SBPJ)",
        "COMMAND CENTER VEHICLE (CCV)",
        "C3i - COMMAND CONTROL COMMUNICATE",
        "COMBAT SIMULATOR",
    ],
    "police": [
        "RIOT CONTROL COMMAND VEHICLE (RCCV)",
        "C3i - COMMAND CONTROL COMMUNICATE",
        "Perimeter Security System (PSS)",
        "ROOM INTERVENTION POCKET DRONE (RIPD)",
        "Smart BP Jacket | IECS (SBPJ)",
        "RADIO SIMULATOR",
    ],
    "air_force": [
        "SWARM DRONES",
        "INTERCEPTOR ANTI DRONES",
        "AI ENABLED DRONE TRACKING SYSTEM",
        "WEAPON LOADING TROLLEY (WLT)",
        "RADAR SIMULATOR",
        "DRONE SIMULATOR",
        "PARACHUTE SIMULATOR",
        "MOBILE ANTI DRONE | DRONE LAUNCH VEHICLE",
    ],
    "navy": [
        "MULTI ROLE DRONE",
        "SWARM DRONES",
        "TELEOPERATED TURRET",
        "COMMAND CENTER VEHICLE (CCV)",
        "RADAR SIMULATOR",
        "AR ENABLED MAINTENANCE (AREM)",
    ],
    "border_security": [
        "TELEOPERATED TURRET",
        "Perimeter Security System (PSS)",
        "INTERCEPTOR ANTI DRONES",
        "AI ENABLED DRONE TRACKING SYSTEM",
        "EXPANSION BASED PORTA CABINS",
        "MOBILE ANTI DRONE | DRONE LAUNCH VEHICLE",
        "Smart BP Jacket | IECS (SBPJ)",
    ],
    "airport_security": [
        "AI ENABLED DRONE TRACKING SYSTEM",
        "INTERCEPTOR ANTI DRONES",
        "MOBILE ANTI DRONE | DRONE LAUNCH VEHICLE",
        "Perimeter Security System (PSS)",
        "C3i - COMMAND CONTROL COMMUNICATE",
    ],
    "vip_security": [
        "AI ENABLED DRONE TRACKING SYSTEM",
        "MOBILE ANTI DRONE | DRONE LAUNCH VEHICLE",
        "Perimeter Security System (PSS)",
        "INTERCEPTOR ANTI DRONES",
    ],
    "ndrf": [
        "NATIONAL DISASTER RESCUE VEHICLE (NDRV)",
        "CHEMICAL BIOLOGICAL RADIOLOGICAL NUCLEAR VEHICLE (CBRN)",
        "EXPANSION BASED PORTA CABINS",
        "SURVEILLANCE EVACUATION ARMED ROBOT (SEAR)",
    ],
    "disaster_management": [
        "NATIONAL DISASTER RESCUE VEHICLE (NDRV)",
        "CHEMICAL BIOLOGICAL RADIOLOGICAL NUCLEAR VEHICLE (CBRN)",
        "EXPANSION BASED PORTA CABINS",
        "Holistic Healing Travel",
    ],
    "defence_psu": [
        "INDIGENISATION",
        "AR ENABLED MAINTENANCE (AREM)",
        "WEAPON LOADING TROLLEY (WLT)",
        "RADAR SIMULATOR",
    ],
    "smart_city": [
        "Perimeter Security System (PSS)",
        "C3i - COMMAND CONTROL COMMUNICATE",
        "Telemedicine Portal",
    ],
    "nsg": [
        "ROOM INTERVENTION POCKET DRONE (RIPD)",
        "Smart BP Jacket | IECS (SBPJ)",
        "COMBAT SIMULATOR",
        "PARACHUTE SIMULATOR",
    ],
}

# ══════════════════════════════════════════════
# MAIN FUNCTION - Org ke liye products nikalo
# ══════════════════════════════════════════════

def get_products_for(org_name: str, org_type: str) -> list:
    """
    Organization ke naam aur type se
    relevant products ki list nikalo
    """
    org_type_lower = org_type.lower().strip()

    # Direct match
    if org_type_lower in ORG_PRODUCT_MAP:
        product_names = ORG_PRODUCT_MAP[org_type_lower]
    else:
        # Keyword match karo
        product_names = []
        for key, products in ORG_PRODUCT_MAP.items():
            if key in org_name.lower() or org_name.lower() in key:
                product_names = products
                break
        # Default - multispecialty
        if not product_names:
            product_names = ORG_PRODUCT_MAP.get("multispecialty", [])

    # Product details attach karo
    result = []
    for name in product_names:
        if name in PRODUCTS:
            result.append({
                "name":   name,
                "domain": PRODUCTS[name]["domain"],
                "short":  PRODUCTS[name]["short"],
                "pitch":  PRODUCTS[name]["pitch"],
            })

    return result[:5]  # Top 5 most relevant


def get_org_type_from_name(org_name: str) -> str:
    """
    Organization ke naam se type guess karo
    """
    name = org_name.lower()

    # Medical checks
    if any(k in name for k in ["eye", "netralaya", "vision", "ophthal"]):
        return "eye_hospital"
    if any(k in name for k in ["dental", "dentist", "smile", "dent"]):
        return "dental_clinic"
    if any(k in name for k in ["cancer", "oncology"]):
        return "cancer_hospital"
    if any(k in name for k in ["diagnostic", "pathlab", "lal path", "metropolis"]):
        return "diagnostic"
    if any(k in name for k in ["nursing college", "nursing school"]):
        return "nursing_college"
    if any(k in name for k in ["medical college", "mbbs", "aiims", "pgimer"]):
        return "medical_college"
    if any(k in name for k in ["skin", "derma", "cosmet"]):
        return "dermatology"
    if any(k in name for k in ["wellness", "ayurveda", "yoga", "naturo"]):
        return "wellness_centre"
    if any(k in name for k in ["rural", "community", "primary health"]):
        return "rural_hospital"
    if any(k in name for k in ["ngo", "foundation", "trust", "charity"]):
        return "ngo"

    # Defence checks
    if any(k in name for k in ["army", "military", "corps", "regiment"]):
        return "army"
    if any(k in name for k in ["air force", "iaf", "airbase"]):
        return "air_force"
    if any(k in name for k in ["navy", "naval", "coast guard"]):
        return "navy"
    if any(k in name for k in ["bsf", "crpf", "cisf", "itbp", "ssb", "paramilitary"]):
        return "paramilitary"
    if any(k in name for k in ["police", "constabulary"]):
        return "police"
    if any(k in name for k in ["border", "bsf", "itbp"]):
        return "border_security"
    if any(k in name for k in ["airport", "aai", "dgca"]):
        return "airport_security"
    if any(k in name for k in ["ndrf", "sdrf", "disaster"]):
        return "ndrf"
    if any(k in name for k in ["drdo", "hal", "ordnance", "dpsu"]):
        return "defence_psu"
    if any(k in name for k in ["smart city", "municipal"]):
        return "smart_city"

    # Default
    return "multispecialty"


def build_outreach_message(org_name: str, dm_name: str, products: list, channel: str) -> str:
    """
    Channel ke hisab se personalized message banao
    channel: 'email', 'whatsapp', 'linkedin'
    """

    product_lines = "\n".join(
        [f"• *{p['name']}* — {p['pitch']}" for p in products]
    )

    if channel == "email":
        return f"""Subject: Medical & Defence Solutions for {org_name} | IRUS Products

Dear {dm_name or 'Sir/Ma\'am'},

I hope this message finds you well.

I am reaching out from IRUS — we specialize in cutting-edge Medical Vehicles and Defence Solutions designed for organizations like {org_name}.

Based on your organization's profile, we believe the following solutions could add significant value:

{product_lines}

We would love to schedule a brief 15-minute call to discuss how these solutions align with your operational needs.

Could we connect this week?

Warm regards,
Abhinav Singhal
IRUS Products Division
📍 Noida Sector 6
📞 +919560921633
🌐 http://www.irus.ind.in/product_armed.html"""

    elif channel == "whatsapp":
        short_products = "\n".join([f"• {p['name']}" for p in products[:3]])
        return f"""Hello {dm_name.split()[0] if dm_name else 'Sir/Ma\'am'} 👋

I'm from *IRUS* — we provide Medical Vehicles & Defence Solutions.

For *{org_name}*, we have:
{short_products}

Can we connect for a quick 10-min call? 🙏

— IRUS Team, Noida"""

    elif channel == "linkedin":
        return f"""Hi {dm_name.split()[0] if dm_name else 'there'},

I came across {org_name} and felt our Medical & Defence solutions could be relevant for you.

We offer {products[0]['name'] if products else 'innovative solutions'} — {products[0]['pitch'] if products else ''}.

Would love to connect and share more. Open to a brief call?

Best,
Abhinav Singhal | IRUS"""

    return ""


# ── Quick test ────────────────────────────────
if __name__ == "__main__":
    # Test karo
    test_orgs = [
        ("Apollo Hospitals", "multispecialty"),
        ("Eye Q Vision", "eye_hospital"),
        ("Clove Dental", "dental_clinic"),
        ("BSF Headquarters", "border_security"),
        ("Indian Air Force Base", "air_force"),
    ]

    for org_name, org_type in test_orgs:
        products = get_products_for(org_name, org_type)
        print(f"\n🏢 {org_name} ({org_type})")
        for p in products:
            print(f"   → {p['name']} [{p['domain']}]")

        msg = build_outreach_message(org_name, "Dr. Sharma", products, "whatsapp")
        print(f"\n   WhatsApp preview:\n{msg[:200]}...")
        print("-" * 50)