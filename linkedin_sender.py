"""
================================================
LINKEDIN AUTO SENDER
================================================
Kaam: n8n se trigger hokar LinkedIn pe msg bhejo
Playwright browser automation use karta hai

Setup:
    pip install playwright flask
    playwright install chromium
    
Run:
    python linkedin_sender.py

Important: Slowly karo - LinkedIn ban kar deta hai
================================================
"""

import os
import time
import random
from flask import Flask, request, jsonify
from playwright.sync_api import sync_playwright
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# ── LinkedIn Credentials ──────────────────────────
LINKEDIN_EMAIL    = os.getenv("LINKEDIN_EMAIL", "")
LINKEDIN_PASSWORD = os.getenv("LINKEDIN_PASSWORD", "")

# ── LinkedIn Bot Class ────────────────────────────
class LinkedInBot:
    def __init__(self):
        self.playwright = None
        self.browser    = None
        self.page       = None
        self.logged_in  = False
    
    def start(self):
        """Browser start karo"""
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=False,  # True karo jab sab set ho jaye
            slow_mo=1000,    # Slow karo - human jaisa lagega
        )
        context = self.browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        )
        self.page = context.new_page()
        
    def login(self):
        """LinkedIn pe login karo"""
        print("🔐 LinkedIn login kar raha hoon...")
        
        self.page.goto("https://www.linkedin.com/login")
        time.sleep(2)
        
        # Email aur password daalo
        self.page.fill("#username", LINKEDIN_EMAIL)
        time.sleep(random.uniform(0.5, 1.5))
        
        self.page.fill("#password", LINKEDIN_PASSWORD)
        time.sleep(random.uniform(0.5, 1.5))
        
        self.page.click('button[type="submit"]')
        time.sleep(3)
        
        # Check login success
        if "feed" in self.page.url or "mynetwork" in self.page.url:
            self.logged_in = True
            print("✅ LinkedIn login successful!")
        else:
            print("❌ LinkedIn login failed!")
            print("   Check karo: LINKEDIN_EMAIL aur LINKEDIN_PASSWORD .env mein")
    
    def send_connection_request(self, linkedin_url: str, hospital_name: str, dm_name: str) -> bool:
        """
        LinkedIn profile pe jaake connection request + message bhejo
        """
        if not self.logged_in:
            self.login()
        
        if not linkedin_url:
            return False
            
        try:
            print(f"\n🔗 LinkedIn: {dm_name} ({hospital_name})")
            
            # Profile page pe jao
            self.page.goto(linkedin_url)
            time.sleep(random.uniform(2, 4))
            
            # "Connect" button dhundho
            connect_btn = None
            try:
                # Direct Connect button
                connect_btn = self.page.locator('button:has-text("Connect")').first
                if not connect_btn.is_visible():
                    connect_btn = None
            except:
                pass
            
            # "More" button mein connect dhundho
            if not connect_btn:
                try:
                    self.page.locator('button:has-text("More")').first.click()
                    time.sleep(1)
                    connect_btn = self.page.locator('span:has-text("Connect")').first
                except:
                    pass
            
            if not connect_btn:
                print(f"   ⚠️  Connect button nahi mila - already connected ya premium")
                return False
            
            connect_btn.click()
            time.sleep(random.uniform(1, 2))
            
            # "Add a note" pe click karo
            try:
                add_note = self.page.locator('button:has-text("Add a note")')
                if add_note.is_visible():
                    add_note.click()
                    time.sleep(1)
                    
                    # Message likho
                    message = f"""Hello {dm_name.split()[0] if dm_name else 'Sir/Ma\'am'},

Main DA Movers (Medical Division) se hoon, Noida Sector 6. Hum Medical Vehicles provide karte hain - Cancer Detection, Blood Delivery, Mobile X-Ray, Dental Vehicles.

{hospital_name} ke liye specifically useful solutions hain hamare paas. 5 minute baat kar sakte hain?

Regards,
[Aapka Naam]"""
                    
                    self.page.fill('textarea[name="message"]', message[:300])  # LinkedIn 300 char limit
                    time.sleep(1)
                    
                    # Send karo
                    self.page.locator('button:has-text("Send")').click()
                    time.sleep(2)
                    
                    print(f"   ✅ Connection + message sent to {dm_name}")
                    return True
                else:
                    # Bina note ke send karo
                    self.page.locator('button:has-text("Send without a note")').click()
                    time.sleep(2)
                    print(f"   ✅ Connection sent (without note) to {dm_name}")
                    return True
                    
            except Exception as e:
                print(f"   ⚠️  Note add nahi ho saka: {e}")
                return False
                
        except Exception as e:
            print(f"   ❌ LinkedIn error: {e}")
            return False
        
        finally:
            # Human jaisi delay - LinkedIn bot detect karta hai
            time.sleep(random.uniform(5, 15))

# Global bot instance
bot = LinkedInBot()

# ── Flask API - n8n yahan call karega ────────────
@app.route("/send-linkedin", methods=["POST"])
def send_linkedin():
    data          = request.json
    linkedin_url  = data.get("linkedin_url", "")
    hospital_name = data.get("hospital_name", "")
    dm_name       = data.get("dm_name", "")
    
    if not linkedin_url:
        return jsonify({"success": False, "error": "LinkedIn URL required"}), 400
    
    success = bot.send_connection_request(linkedin_url, hospital_name, dm_name)
    
    if success:
        return jsonify({"success": True, "message": f"LinkedIn message sent to {dm_name}"})
    else:
        return jsonify({"success": False, "error": "Message send nahi ho saka"}), 500

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "running",
        "linkedin": "connected" if bot.logged_in else "not logged in"
    })

# ── Main ─────────────────────────────────────────
if __name__ == "__main__":
    print("\n🔗 LinkedIn Sender starting...")
    
    # Browser start karo
    bot.start()
    bot.login()
    
    print("\n🌐 LinkedIn API Server: http://localhost:3002")
    print("n8n mein yeh URL use karo:")
    print("   POST http://localhost:3002/send-linkedin\n")
    
    # Flask server chalao
    app.run(port=3002, debug=False)
