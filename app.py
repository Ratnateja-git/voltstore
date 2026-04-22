from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

phones = {
    "iphone15": {"aliases": ["iphone 15", "15 pro", "15 pro max"], "data": {"max_watt": "20W-27W", "type": "PD Fast Charging", "port": "USB-C"}},
    "iphone14": {"aliases": ["iphone 14", "14 plus", "14 pro"], "data": {"max_watt": "20W", "type": "Lightning PD", "port": "Lightning"}},
    "s24ultra": {"aliases": ["s24 ultra", "s24u", "galaxy s24"], "data": {"max_watt": "45W", "type": "Super Fast Charging 2.0", "port": "USB-C"}},
    "s23ultra": {"aliases": ["s23 ultra", "s23u"], "data": {"max_watt": "45W", "type": "Super Fast Charging 2.0", "port": "USB-C"}},
    "oneplus12": {"aliases": ["oneplus 12", "op12"], "data": {"max_watt": "100W", "type": "SuperVOOC", "port": "USB-C"}},
    "oneplus11": {"aliases": ["oneplus 11", "op11"], "data": {"max_watt": "100W", "type": "SuperVOOC", "port": "USB-C"}},
    "pixel8": {"aliases": ["pixel 8", "pixel 8 pro"], "data": {"max_watt": "27W-30W", "type": "USB-PD PPS", "port": "USB-C"}},
    "nothing2": {"aliases": ["nothing phone 2", "nothing 2"], "data": {"max_watt": "45W", "type": "PD 3.0 PPS", "port": "USB-C"}},
    "vivox100": {"aliases": ["vivo x100 pro", "x100"], "data": {"max_watt": "120W", "type": "FlashCharge", "port": "USB-C"}},
    "xiaomi14": {"aliases": ["xiaomi 14", "mi 14"], "data": {"max_watt": "90W", "type": "HyperCharge", "port": "USB-C"}},
        }# Note: Add all your 50+ entries here following this structure

products = [
    {"id": 1, "category": "Charger", "name": "VoltTitan 65W GaN", "price": 2499, "desc": "Universal Fast Charger", "image": "/static/images/charger1.jpeg"},
    {"id": 2, "category": "Charger", "name": "Nano 20W iPhone Plug", "price": 999, "desc": "Compact PD charging", "image": "/static/images/charger2.jpeg"},
    {"id": 3, "category": "Charger", "name": "SuperVOOC 100W Brick", "price": 1899, "desc": "Original Speed for OP/Vivo", "image": "/static/images/charger3.jpeg"},
    {"id": 4, "category": "Charger", "name": "Samsung 45W Type-C", "price": 1499, "desc": "Official SFC 2.0 Tech", "image": "/static/images/charger4.jpeg"},

    {"id": 5, "category": "Cover", "name": "Carbon Fiber MagSafe Case", "price": 799, "desc": "Military Grade Protection", "image": "/static/images/case1.jpeg"},
    {"id": 6, "category": "Cover", "name": "Liquid Silicone Soft Case", "price": 399, "desc": "Anti-scratch matte finish", "image": "/static/images/case2.jpeg"},
    {"id": 7, "category": "Cover", "name": "Clear Crystal Armor", "price": 499, "desc": "Show off your phone color", "image": "/static/images/case3.jpeg"},

    {"id": 8, "category": "Cable", "name": "240W Braided Type-C Cable", "price": 599, "desc": "Unbreakable 2-meter length", "image": "/static/images/cable1.jpeg"},
    {"id": 9, "category": "Power", "name": "20000mAh HyperPower Bank", "price": 2999, "desc": "Charges 3 devices at once", "image": "/static/images/power1.jpeg"},
    {"id": 10, "category": "Screen", "name": "9H Tempered Glass Pack", "price": 299, "desc": "Edge-to-edge protection", "image": "/static/images/glass1.jpeg"},
]

class ChatRequest(BaseModel):
    message: str

@app.get("/", response_class=HTMLResponse)
def home():
    with open("templates/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/api/products")
def get_products():
    return products

@app.post("/chat")
async def chat(req: ChatRequest):
    query = req.message.lower().replace(" ", "")
    for key, val in phones.items():
        if any(alias.replace(" ", "") in query for alias in val["aliases"]) or key in query:
            return {"result": {"status": "success", "data": val["data"]}}
    
    return {"result": {"status": "error", "message": "I'm not sure about that model."}}