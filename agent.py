"""
================================================
HOSPITAL AI AGENT - UPDATED WITH PRODUCTS
================================================
Ab agent automatically decide karega:
- Kaunsa organization → kaunsa product
- Personalized message banayega
- n8n ko bhejega with product details
================================================
FIXES APPLIED:
  ✅ Google Places → Serper Places API (SERPER_KEY use hoga)
  ✅ Overpass API (OpenStreetMap) as free fallback if no Serper key
  ✅ Google Sheets fail hone par CSV backup automatic
================================================
"""

import os, time, json, csv, requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime

# Products database import karo
from products import get_products_for, get_org_type_from_name, build_outreach_message

load_dotenv()

SERPER_KEY   = os.getenv("SERPER_API_KEY")
HUNTER_KEY   = os.getenv("HUNTER_API_KEY")
APOLLO_KEY   = os.getenv("APOLLO_API_KEY")
SHEET_ID     = os.getenv("GOOGLE_SHEET_ID")
N8N_WEBHOOK  = os.getenv("N8N_WEBHOOK_URL")
BASE_LAT     = float(os.getenv("BASE_LAT", "28.5708"))
BASE_LNG     = float(os.getenv("BASE_LNG", "77.3260"))

CSV_BACKUP   = "agent_output.csv"

# ── Search Queries ────────────────────────────
SEARCH_QUERIES = [
    # Medical - Nearby
    "hospitals near Noida Sector 6 Delhi NCR",
    "eye hospitals near Noida Delhi NCR",
    "dental clinics near Noida Delhi NCR",
    "Clove Dental Noida Delhi NCR",
    "multispecialty hospitals Noida Greater Noida",
    "cancer hospitals Delhi NCR",
    "diagnostic centre Noida Delhi",
    "Apollo Fortis Max hospital Delhi NCR",
    # Medical - Pan India
    "Apollo Hospitals India branches",
    "Narayana Health India locations",
    "Aravind Eye Hospital India",
    "Dr Agarwals Eye Hospital branches",
    "Clove Dental India locations",
    "Sabka Dentist India branches",
    # Defence - Pan India
    "BSF headquarters India",
    "CRPF headquarters India",
    "Indian Army corps headquarters",
    "CISF headquarters India",
    "NDRF battalions India",
    "Indian Air Force base locations",
]

# ── [FIX] Serper Places API (Google Places replacement) ──
def search_places_serper(query):
    """
    Uses Serper.dev /places endpoint - replaces Google Places API.
    Returns same data: name, address, phone, website.
    Sign up free at https://serper.dev → API Keys tab.
    """
    url = "https://google.serper.dev/places"
    headers = {"X-API-KEY": SERPER_KEY, "Content-Type": "application/json"}
    payload = {"q": query, "gl": "in", "hl": "en"}
    try:
        res = requests.post(url, headers=headers, json=payload, timeout=15)
        res.raise_for_status()
        places = res.json().get("places", [])
        normalized = []
        for p in places:
            normalized.append({
                "name":    p.get("title", ""),
                "address": p.get("address", ""),
                "phone":   p.get("phoneNumber", p.get("phone", "")),
                "website": p.get("website", ""),
                "lat":     p.get("latitude"),
                "lng":     p.get("longitude"),
            })
        print(f"   ✅ {len(normalized)} found (Serper)")
        return normalized
    except Exception as e:
        print(f"   ❌ Serper error: {e}")
        return []

# ── [FIX] Overpass API fallback (100% free, no key needed) ──
def search_places_overpass(query):
    """
    OpenStreetMap Overpass API - completely free, no API key.
    Used as fallback when SERPER_KEY is missing.
    Works best for hospitals, clinics, dentists near Noida.
    """
    # Map query keywords to OSM amenity tags
    amenity_map = {
        "hospital":    "hospital",
        "eye":         "hospital",
        "dental":      "dentist",
        "dentist":     "dentist",
        "clinic":      "clinic",
        "diagnostic":  "clinic",
        "cancer":      "hospital",
        "pharmacy":    "pharmacy",
    }
    amenity = "hospital"
    q_lower = query.lower()
    for keyword, tag in amenity_map.items():
        if keyword in q_lower:
            amenity = tag
            break

    # Bounding box around Noida/Delhi NCR
    south, west, north, east = 28.40, 76.90, 28.90, 77.60

    overpass_url = "https://overpass-api.de/api/interpreter"
    overpass_query = f"""
    [out:json][timeout:30];
    (
      node["amenity"="{amenity}"]({south},{west},{north},{east});
      way["amenity"="{amenity}"]({south},{west},{north},{east});
    );
    out center;
    """
    try:
        res = requests.post(overpass_url, data={"data": overpass_query}, timeout=35)
        elements = res.json().get("elements", [])
        normalized = []
        for el in elements:
            tags = el.get("tags", {})
            name = tags.get("name") or tags.get("name:en", "")
            if not name:
                continue
            lat = el.get("lat") or el.get("center", {}).get("lat")
            lng = el.get("lon") or el.get("center", {}).get("lon")
            normalized.append({
                "name":    name,
                "address": tags.get("addr:full", tags.get("addr:street", "")),
                "phone":   tags.get("phone", tags.get("contact:phone", "")),
                "website": tags.get("website", tags.get("contact:website", "")),
                "lat":     lat,
                "lng":     lng,
            })
        print(f"   ✅ {len(normalized)} found (Overpass/OSM fallback)")
        return normalized
    except Exception as e:
        print(f"   ❌ Overpass error: {e}")
        return []

# ── Unified search function (auto-picks best source) ──────
def search_nearby_places(query):
    print(f"\n🔍 Searching: {query}")
    if SERPER_KEY:
        results = search_places_serper(query)
        if results:
            return results
        print("   ⚠️  Serper returned 0 results, trying Overpass fallback...")
    else:
        print("   ⚠️  SERPER_API_KEY not set, using free Overpass API...")
    return search_places_overpass(query)

# ── Website Scraper ───────────────────────────
def scrape_contact(website):
    if not website:
        return {}
    import re
    headers = {"User-Agent": "Mozilla/5.0"}
    for url in [website.rstrip("/") + "/contact-us", website.rstrip("/") + "/contact", website]:
        try:
            res = requests.get(url, headers=headers, timeout=8)
            if res.status_code != 200:
                continue
            text = BeautifulSoup(res.text, "html.parser").get_text()
            phones = re.findall(r'(?:\+91[-\s]?)?[6-9]\d{9}|1800[-\s]\d{3}[-\s]\d{4}', text)
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
            emails = [e for e in emails if not any(x in e.lower() for x in ["example","noreply","test"])]
            if phones or emails:
                return {"phone": phones[0] if phones else "", "email": emails[0] if emails else ""}
        except:
            continue
    return {}

# ── Hunter.io ─────────────────────────────────
def find_email(domain, company):
    if not domain or not HUNTER_KEY:
        return ""
    try:
        res = requests.get("https://api.hunter.io/v2/domain-search",
                           params={"domain": domain, "api_key": HUNTER_KEY, "limit": 3}, timeout=10)
        emails = res.json().get("data", {}).get("emails", [])
        for e in emails:
            pos = e.get("position", "").lower()
            if any(t in pos for t in ["ceo","md","director","manager","head"]):
                return e.get("value", "")
        return emails[0].get("value", "") if emails else ""
    except:
        return ""

# ── Apollo.io ─────────────────────────────────
def find_dm(company, domain):
    if not APOLLO_KEY:
        return {}
    try:
        res = requests.post("https://api.apollo.io/v1/mixed_people/search",
            json={"api_key": APOLLO_KEY, "q_organization_name": company,
                  "person_titles": ["CEO","Managing Director","Director","Administrator"], "per_page": 1},
            headers={"Content-Type": "application/json"}, timeout=10)
        people = res.json().get("people", [])
        if people:
            p = people[0]
            phones = p.get("phone_numbers", [])
            return {"dm_name": p.get("name",""), "dm_title": p.get("title",""),
                    "dm_email": p.get("email",""), "dm_linkedin": p.get("linkedin_url",""),
                    "dm_phone": phones[0].get("sanitized_number","") if phones else ""}
    except:
        pass
    return {}

# ── [FIX] Google Sheets Setup with graceful fallback ──────
SHEET_HEADERS = [
    "S.No", "Category", "Org Type", "Name", "City", "Address",
    "Official Phone", "Website", "Scraped Phone", "Scraped Email",
    "Hunter Email", "DM Name", "DM Title", "DM Email", "DM LinkedIn",
    "DM Phone", "Products Suggested", "Email Message",
    "WhatsApp Message", "LinkedIn Message", "Status", "Date Added"
]

def setup_sheet():
    try:
        creds = Credentials.from_service_account_file("credentials.json",
            scopes=["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"])
        client = gspread.authorize(creds)
        sheet = client.open_by_key(SHEET_ID).sheet1
        if not sheet.row_values(1):
            sheet.append_row(SHEET_HEADERS)
        print("✅ Google Sheets connected!")
        return sheet
    except Exception as e:
        print(f"⚠️  Sheets unavailable: {e}")
        print(f"📁 CSV fallback active → data will save to: {CSV_BACKUP}")
        # Create CSV with headers if it doesn't exist yet
        if not os.path.isfile(CSV_BACKUP):
            with open(CSV_BACKUP, "w", newline="", encoding="utf-8") as f:
                csv.DictWriter(f, fieldnames=SHEET_HEADERS).writeheader()
        return None  # Signal to use CSV fallback

def save_to_sheet(sheet, data, row_num):
    row = [
        row_num,
        data.get("category", ""),       data.get("org_type", ""),
        data.get("name", ""),            data.get("city", ""),
        data.get("address", ""),         data.get("official_phone", ""),
        data.get("website", ""),         data.get("scraped_phone", ""),
        data.get("scraped_email", ""),   data.get("hunter_email", ""),
        data.get("dm_name", ""),         data.get("dm_title", ""),
        data.get("dm_email", ""),        data.get("dm_linkedin", ""),
        data.get("dm_phone", ""),        data.get("products_suggested", ""),
        data.get("email_msg", "")[:500], data.get("whatsapp_msg", ""),
        data.get("linkedin_msg", ""),    "Pending",
        datetime.now().strftime("%d-%m-%Y %H:%M"),
    ]
    try:
        sheet.append_row(row)
        print(f"   📊 Saved to Sheets: {data.get('name','')}")
    except Exception as e:
        print(f"   ❌ Sheet save error: {e}")

# ── [FIX] CSV Fallback Save ───────────────────
def save_to_csv(data, row_num):
    row = {
        "S.No":               row_num,
        "Category":           data.get("category", ""),
        "Org Type":           data.get("org_type", ""),
        "Name":               data.get("name", ""),
        "City":               data.get("city", ""),
        "Address":            data.get("address", ""),
        "Official Phone":     data.get("official_phone", ""),
        "Website":            data.get("website", ""),
        "Scraped Phone":      data.get("scraped_phone", ""),
        "Scraped Email":      data.get("scraped_email", ""),
        "Hunter Email":       data.get("hunter_email", ""),
        "DM Name":            data.get("dm_name", ""),
        "DM Title":           data.get("dm_title", ""),
        "DM Email":           data.get("dm_email", ""),
        "DM LinkedIn":        data.get("dm_linkedin", ""),
        "DM Phone":           data.get("dm_phone", ""),
        "Products Suggested": data.get("products_suggested", ""),
        "Email Message":      data.get("email_msg", "")[:500],
        "WhatsApp Message":   data.get("whatsapp_msg", ""),
        "LinkedIn Message":   data.get("linkedin_msg", ""),
        "Status":             "Pending",
        "Date Added":         datetime.now().strftime("%d-%m-%Y %H:%M"),
    }
    try:
        with open(CSV_BACKUP, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=SHEET_HEADERS)
            writer.writerow(row)
        print(f"   📁 Saved to CSV: {data.get('name','')}")
    except Exception as e:
        print(f"   ❌ CSV save error: {e}")

# ── n8n Trigger ───────────────────────────────
def trigger_n8n(data):
    if not N8N_WEBHOOK or "localhost" in N8N_WEBHOOK:
        return
    try:
        res = requests.post(N8N_WEBHOOK, json=data, timeout=10)
        if res.status_code == 200:
            print(f"   🚀 n8n triggered!")
    except Exception as e:
        print(f"   ❌ n8n error: {e}")

# ── Main Agent ────────────────────────────────
def run_agent():
    print("=" * 55)
    print("  IRUS AI AGENT - Starting...")
    print("  Medical + Defence Products")
    print("  Base: Noida Sector 6")
    print("=" * 55)

    # Print active config
    print(f"\n📡 Data Source : {'Serper API ✅' if SERPER_KEY else 'Overpass API (free fallback) ✅'}")
    print(f"📊 Storage     : Google Sheets + CSV backup")
    print(f"🔑 Hunter.io   : {'✅' if HUNTER_KEY else '❌ Not set'}")
    print(f"🔑 Apollo.io   : {'✅' if APOLLO_KEY else '❌ Not set'}\n")

    sheet   = setup_sheet()
    seen    = {}
    row_num = 1

    for query in SEARCH_QUERIES:
        places = search_nearby_places(query)

        for place in places:
            name = place.get("name", "").strip()
            if not name or name in seen:
                continue

            # All fields come directly from Serper/Overpass now (no extra API call needed)
            address = place.get("address", "")
            phone   = place.get("phone", "")
            website = place.get("website", "")
            city    = address.split(",")[-3].strip() if len(address.split(",")) > 2 else "Delhi NCR"

            # Org type + products
            org_type     = get_org_type_from_name(name)
            products     = get_products_for(name, org_type)
            product_names = " | ".join([p["name"] for p in products])

            # Contact enrichment
            contact      = scrape_contact(website)
            domain       = (website.replace("https://","").replace("http://","")
                                   .replace("www.","").split("/")[0]) if website else ""
            hunter_email = find_email(domain, name)
            dm           = find_dm(name, domain)

            # Messages
            dm_name      = dm.get("dm_name", "")
            email_msg    = build_outreach_message(name, dm_name, products, "email")
            whatsapp_msg = build_outreach_message(name, dm_name, products, "whatsapp")
            linkedin_msg = build_outreach_message(name, dm_name, products, "linkedin")

            is_defence = org_type in [
                "army","air_force","navy","police","paramilitary",
                "border_security","airport_security","ndrf","defence_psu",
                "smart_city","nsg"
            ]

            data = {
                "name":               name,
                "category":           "Defence" if is_defence else "Medical",
                "org_type":           org_type,
                "city":               city,
                "address":            address,
                "official_phone":     phone,
                "website":            website,
                "scraped_phone":      contact.get("phone", ""),
                "scraped_email":      contact.get("email", ""),
                "hunter_email":       hunter_email,
                "dm_name":            dm_name,
                "dm_title":           dm.get("dm_title", ""),
                "dm_email":           dm.get("dm_email", ""),
                "dm_linkedin":        dm.get("dm_linkedin", ""),
                "dm_phone":           dm.get("dm_phone", ""),
                "products_suggested": product_names,
                "email_msg":          email_msg,
                "whatsapp_msg":       whatsapp_msg,
                "linkedin_msg":       linkedin_msg,
            }

            seen[name] = True
            row_num   += 1

            print(f"\n[{row_num}] ✅ {name} → {org_type}")
            print(f"      📦 Products: {product_names[:60]}...")
            print(f"      📞 {phone or contact.get('phone','N/A')}")
            print(f"      📧 {hunter_email or contact.get('email','N/A')}")
            print(f"      👤 {dm_name or 'N/A'}")

            # Save to Sheets if available, else CSV
            if sheet:
                save_to_sheet(sheet, data, row_num)
            else:
                save_to_csv(data, row_num)

            trigger_n8n(data)
            time.sleep(1)

        time.sleep(2)

    # JSON backup (always)
    with open("agent_backup.json", "w", encoding="utf-8") as f:
        json.dump(list(seen.keys()), f, ensure_ascii=False, indent=2)

    print("\n" + "=" * 55)
    print(f"  ✅ DONE! Total: {len(seen)} organizations")
    print(f"  📊 Saved to: {'Google Sheets' if sheet else f'CSV → {CSV_BACKUP}'}")
    print(f"  🚀 n8n triggered for all")
    print("=" * 55)

if __name__ == "__main__":
    run_agent()