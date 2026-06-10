/**
 * ================================================
 * WHATSAPP AUTO SENDER
 * ================================================
 * Kaam: n8n se trigger hokar WhatsApp pe msg bhejo
 * 
 * Setup:
 *   npm install whatsapp-web.js qrcode-terminal express
 *   node whatsapp_sender.js
 * 
 * Pehli baar QR scan karo apne WhatsApp se
 * Phir sab automatic hoga
 * ================================================
 */

const { Client, LocalAuth } = require("whatsapp-web.js");
const qrcode  = require("qrcode-terminal");
const express = require("express");

const app  = express();
app.use(express.json());

// ── WhatsApp Client Setup ─────────────────────────
const client = new Client({
    authStrategy: new LocalAuth(), // Session save hogi - baar baar scan nahi karna
    puppeteer: {
        headless: true,
        args: ["--no-sandbox", "--disable-setuid-sandbox"],
    },
});

// QR Code dikhao (pehli baar)
client.on("qr", (qr) => {
    console.log("\n📱 WhatsApp QR Code scan karo:");
    qrcode.generate(qr, { small: true });
    console.log("Apne WhatsApp se yeh QR scan karo");
    console.log("WhatsApp > Linked Devices > Link a Device\n");
});

// Connected!
client.on("ready", () => {
    console.log("✅ WhatsApp connected and ready!");
    console.log("🚀 Server listening on port 3001");
});

client.on("auth_failure", () => {
    console.log("❌ WhatsApp auth failed - dobara try karo");
});

// ── Message bhejne ka function ────────────────────
async function sendWhatsAppMessage(phone, message) {
    try {
        // Phone number format karo (India +91)
        let formatted = phone.replace(/[\s\-\(\)]/g, "");
        if (formatted.startsWith("0")) {
            formatted = "91" + formatted.slice(1);
        } else if (formatted.startsWith("+91")) {
            formatted = formatted.slice(1);
        } else if (!formatted.startsWith("91")) {
            formatted = "91" + formatted;
        }
        
        const chatId = `${formatted}@c.us`;
        
        // Check karo number WhatsApp pe hai ya nahi
        const isRegistered = await client.isRegisteredUser(chatId);
        if (!isRegistered) {
            return { 
                success: false, 
                error: "Number WhatsApp pe registered nahi hai" 
            };
        }
        
        // Message bhejo
        await client.sendMessage(chatId, message);
        console.log(`✅ WhatsApp sent to: ${phone}`);
        return { success: true };
        
    } catch (error) {
        console.error(`❌ WhatsApp error: ${error.message}`);
        return { success: false, error: error.message };
    }
}

// ── API Endpoint - n8n yahan call karega ─────────
app.post("/send-whatsapp", async (req, res) => {
    const { phone, hospital_name, dm_name, vehicle_type, city } = req.body;
    
    if (!phone || !hospital_name) {
        return res.status(400).json({ 
            error: "phone aur hospital_name required hai" 
        });
    }
    
    // Message template - personalized
    const message = `Hello ${dm_name || "Sir/Ma'am"},

Mera naam [Aapka Naam] hai, main DA Movers (Aditya Yadav Packers & Movers) se hoon, Noida Sector 6 se.

Hum *Medical Vehicles* provide karte hain jo aapke hospital ke liye useful ho sakti hain:

🚑 *${vehicle_type || "Medical Vehicle Solutions"}*
• Cancer Detection Vehicles
• Blood Delivery Vehicles  
• Mobile Diagnostic & Path Lab
• Mobile X-Ray Vehicles
• Dental Vehicles

*${hospital_name}* jaisi reputed organization ke liye humari services perfectly suited hain.

Kya aap 15 minute ka call schedule kar sakte hain?

*DA Movers - Medical Division*
📍 Noida Sector 6
📞 +919810921633`;

    const result = await sendWhatsAppMessage(phone, message);
    
    if (result.success) {
        res.json({ 
            success: true, 
            message: `WhatsApp sent to ${hospital_name}` 
        });
    } else {
        res.status(500).json({ 
            success: false, 
            error: result.error 
        });
    }
});

// Optional browser-friendly GET endpoint for sanity checks
app.get("/send-whatsapp", (req, res) => {
    res.json({
        status: "ready",
        message: "Use POST /send-whatsapp with phone and hospital_name in JSON body",
        example: {
            phone: "+917017523537",
            hospital_name: "Example Hospital"
        }
    });
});

// Health check endpoint
app.get("/health", (req, res) => {
    res.json({ 
        status: "running", 
        whatsapp: client.info ? "connected" : "connecting" 
    });
});

// ── Server + WhatsApp dono start karo ────────────
const PORT = 3001;
app.listen(PORT, () => {
    console.log(`\n🌐 WhatsApp Server: http://localhost:${PORT}`);
    console.log("n8n mein yeh URL use karo:");
    console.log(`   POST http://localhost:${PORT}/send-whatsapp\n`);
});

client.initialize();
