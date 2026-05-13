"""
ShopAgent AI - Product catalog and agent tool functions.
"""
import random
import string
from datetime import datetime, timedelta


PRODUCTS = [
    {"id": "P001", "name": "Stripe Atlas Hoodie", "category": "Apparel", "price": 65.00, "brand": "Stripe", "stock": 12, "rating": 4.8, "description": "Signature purple hoodie from Stripe Atlas. Premium cotton blend."},
    {"id": "P002", "name": "Plaid Developer Tee", "category": "Apparel", "price": 32.00, "brand": "Plaid", "stock": 47, "rating": 4.5, "description": "Soft cotton t-shirt with Plaid logo. Black."},
    {"id": "P003", "name": "Visa Cardholder Wallet", "category": "Accessories", "price": 89.00, "brand": "Visa", "stock": 8, "rating": 4.7, "description": "Slim leather wallet with RFID protection."},
    {"id": "P004", "name": "Mastercard Vintage Cap", "category": "Apparel", "price": 28.00, "brand": "Mastercard", "stock": 23, "rating": 4.3, "description": "Embroidered cap with retro Mastercard logo."},
    {"id": "P005", "name": "Coinbase Crypto Sweatshirt", "category": "Apparel", "price": 78.00, "brand": "Coinbase", "stock": 15, "rating": 4.6, "description": "Heavyweight sweatshirt with bitcoin logo embroidery."},
    {"id": "P006", "name": "Mechanical Keyboard Tactile", "category": "Tech", "price": 145.00, "brand": "Keychron", "stock": 6, "rating": 4.9, "description": "75% wireless mechanical keyboard. Brown switches. RGB backlit."},
    {"id": "P007", "name": "Wireless Ergonomic Mouse", "category": "Tech", "price": 79.00, "brand": "Logitech", "stock": 34, "rating": 4.7, "description": "MX Master 3 alternative. 8K DPI sensor. USB-C."},
    {"id": "P008", "name": "USB-C Hub 7-in-1", "category": "Tech", "price": 49.99, "brand": "Anker", "stock": 28, "rating": 4.5, "description": "HDMI 4K, 3x USB-A, SD, microSD, 100W PD passthrough."},
    {"id": "P009", "name": "Standing Desk Mat", "category": "Office", "price": 89.00, "brand": "ErgoLab", "stock": 19, "rating": 4.4, "description": "Anti-fatigue standing mat. Memory foam."},
    {"id": "P010", "name": "27-inch 4K Monitor", "category": "Tech", "price": 449.00, "brand": "Dell", "stock": 4, "rating": 4.8, "description": "U2723QE. USB-C 90W charging. Color accurate."},
    {"id": "P011", "name": "Stripe Ceramic Mug", "category": "Drinkware", "price": 22.00, "brand": "Stripe", "stock": 56, "rating": 4.6, "description": "Matte black ceramic mug with embossed Stripe logo. 12oz."},
    {"id": "P012", "name": "Plaid Insulated Tumbler", "category": "Drinkware", "price": 35.00, "brand": "Plaid", "stock": 41, "rating": 4.7, "description": "Vacuum-insulated stainless steel. 20oz."},
    {"id": "P013", "name": "Coffee Subscription 3mo", "category": "Food", "price": 60.00, "brand": "Blue Bottle", "stock": 100, "rating": 4.8, "description": "Single-origin coffee delivered monthly."},
    {"id": "P014", "name": "Coinbase Cold Brew Pitcher", "category": "Drinkware", "price": 42.00, "brand": "Coinbase", "stock": 9, "rating": 4.4, "description": "Glass cold brew pitcher with stainless filter."},
    {"id": "P015", "name": "Payments Systems in the US", "category": "Books", "price": 49.00, "brand": "Glenbrook", "stock": 22, "rating": 4.9, "description": "The bible of payments. 4th edition."},
    {"id": "P016", "name": "The Anatomy of the Swipe", "category": "Books", "price": 18.00, "brand": "Amazon", "stock": 88, "rating": 4.6, "description": "Card payment systems explained."},
    {"id": "P017", "name": "Working in Public", "category": "Books", "price": 22.00, "brand": "Stripe Press", "stock": 35, "rating": 4.7, "description": "Nadia Eghbal on open source. Hardcover."},
    {"id": "P018", "name": "The Power Law", "category": "Books", "price": 24.00, "brand": "Penguin", "stock": 17, "rating": 4.5, "description": "Sebastian Mallaby on venture capital history."},
    {"id": "P019", "name": "Leather Notebook A5", "category": "Office", "price": 38.00, "brand": "Moleskine", "stock": 64, "rating": 4.5, "description": "240 pages dotted. Leather cover. Pen loop."},
    {"id": "P020", "name": "Mechanical Pencil Set", "category": "Office", "price": 24.00, "brand": "Rotring", "stock": 31, "rating": 4.8, "description": "Rotring 600. 0.5mm + 0.7mm. Brass body."},
    {"id": "P021", "name": "Desk Lamp Bias Lighting", "category": "Office", "price": 89.00, "brand": "BenQ", "stock": 11, "rating": 4.7, "description": "ScreenBar Plus. USB-C powered."},
    {"id": "P022", "name": "Notion Plus 1-year", "category": "Software", "price": 96.00, "brand": "Notion", "stock": 500, "rating": 4.8, "description": "12 months of Notion Plus. Unlimited uploads."},
    {"id": "P023", "name": "Linear Premium 1-year", "category": "Software", "price": 144.00, "brand": "Linear", "stock": 500, "rating": 4.9, "description": "Modern issue tracking. 12 months."},
    {"id": "P024", "name": "Superhuman Email 6mo", "category": "Software", "price": 180.00, "brand": "Superhuman", "stock": 500, "rating": 4.6, "description": "Fastest email experience. 6 months prepaid."},
    {"id": "P025", "name": "Premium Snack Box Monthly", "category": "Food", "price": 35.00, "brand": "Snack Magic", "stock": 75, "rating": 4.4, "description": "Curated office snack box. 20 items per box."},
    {"id": "P026", "name": "Dark Chocolate Bar 70 Percent", "category": "Food", "price": 8.00, "brand": "Tonys", "stock": 200, "rating": 4.7, "description": "Single-origin Ghana cocoa. Fairtrade."},
    {"id": "P027", "name": "Patagonia R1 Pullover", "category": "Apparel", "price": 159.00, "brand": "Patagonia", "stock": 7, "rating": 4.9, "description": "Classic fleece pullover. Recycled polyester."},
    {"id": "P028", "name": "Bose QuietComfort 45 Headphones", "category": "Tech", "price": 279.00, "brand": "Bose", "stock": 5, "rating": 4.8, "description": "Wireless noise-cancelling. 24h battery."},
    {"id": "P029", "name": "Kindle Paperwhite 16GB", "category": "Tech", "price": 149.99, "brand": "Amazon", "stock": 14, "rating": 4.7, "description": "6.8 inch display. Waterproof. Warm light."},
    {"id": "P030", "name": "Yeti Rambler 30oz", "category": "Drinkware", "price": 38.00, "brand": "Yeti", "stock": 52, "rating": 4.8, "description": "Insulated tumbler. MagSlider lid. Stainless steel."},
]

PROMO_CODES = {
    "WELCOME10": {"discount_pct": 10, "min_order": 0, "description": "10 percent off your first order"},
    "FINTECH25": {"discount_pct": 25, "min_order": 100, "description": "25 percent off orders 100+"},
    "STRIPE5": {"discount_pct": 5, "min_order": 0, "description": "5 percent off everything"},
    "FREESHIP": {"discount_pct": 0, "min_order": 50, "description": "Free shipping on 50+"},
}


def search_products(query="", max_price=10000.0, category=""):
    results = PRODUCTS.copy()
    q = query.lower().strip() if query else ""
    if q:
        words = q.split()
        def matches(p):
            haystack = (p["name"] + " " + p["description"] + " " + p["brand"] + " " + p["category"]).lower()
            return all(w in haystack for w in words)
        results = [p for p in results if matches(p)]
    if max_price < 10000:
        results = [p for p in results if p["price"] <= max_price]
    if category:
        results = [p for p in results if p["category"].lower() == category.lower()]
    results = sorted(results, key=lambda p: p["rating"], reverse=True)[:8]
    return {"found": len(results), "products": [{"id": p["id"], "name": p["name"], "price": p["price"], "brand": p["brand"], "rating": p["rating"]} for p in results]}


def get_product_details(product_id):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        return {"error": "Product not found"}
    return product


def check_inventory(product_id):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        return {"error": "Product not found"}
    if product["stock"] == 0:
        return {"in_stock": False, "stock": 0, "ship_date": "Backordered 4-6 weeks"}
    ship_days = 2 if product["stock"] > 20 else 4 if product["stock"] > 5 else 7
    return {"in_stock": True, "stock": product["stock"], "ship_date": (datetime.now() + timedelta(days=ship_days)).strftime("%b %d, %Y"), "shipping_cost": 0 if product["price"] >= 50 else 6.99}


def apply_promo_code(code, subtotal):
    code = code.upper().strip()
    if code not in PROMO_CODES:
        return {"valid": False, "error": "Invalid code"}
    promo = PROMO_CODES[code]
    if subtotal < promo["min_order"]:
        return {"valid": False, "error": "Min order " + str(promo["min_order"])}
    discount = subtotal * promo["discount_pct"] / 100
    return {"valid": True, "code": code, "discount_pct": promo["discount_pct"], "discount_amount": round(discount, 2), "description": promo["description"]}


def execute_checkout(product_id, payment_method="card_visa_4242", promo_code=""):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        return {"error": "Product not found"}
    if product["stock"] == 0:
        return {"error": "Out of stock"}
    subtotal = product["price"]
    discount = 0.0
    promo_applied = None
    if promo_code:
        promo_result = apply_promo_code(promo_code, subtotal)
        if promo_result.get("valid"):
            discount = promo_result["discount_amount"]
            promo_applied = promo_result["code"]
    shipping = 0 if subtotal - discount >= 50 else 6.99
    tax = round((subtotal - discount) * 0.0875, 2)
    total = round(subtotal - discount + shipping + tax, 2)
    order_id = "ORD-" + "".join(random.choices(string.digits, k=8))
    txn_hash = "0x" + "".join(random.choices(string.hexdigits.lower(), k=12)) + "..."
    return {"status": "completed", "order_id": order_id, "product_name": product["name"], "product_id": product_id, "subtotal": subtotal, "discount": discount, "promo_applied": promo_applied, "shipping": shipping, "tax": tax, "total": total, "payment_method": payment_method, "txn_hash": txn_hash, "settlement_ms": random.randint(180, 420), "estimated_delivery": (datetime.now() + timedelta(days=random.randint(3, 7))).strftime("%b %d, %Y")}


TOOL_REGISTRY = {"search_products": search_products, "get_product_details": get_product_details, "check_inventory": check_inventory, "apply_promo_code": apply_promo_code, "execute_checkout": execute_checkout}

GEMINI_TOOL_DECLARATIONS = [
    {"name": "search_products", "description": "Search the product catalog by query, max price, or category.", "parameters": {"type": "object", "properties": {"query": {"type": "string"}, "max_price": {"type": "number"}, "category": {"type": "string"}}}},
    {"name": "get_product_details", "description": "Get detailed info about a product by ID.", "parameters": {"type": "object", "properties": {"product_id": {"type": "string"}}, "required": ["product_id"]}},
    {"name": "check_inventory", "description": "Check stock and ship date.", "parameters": {"type": "object", "properties": {"product_id": {"type": "string"}}, "required": ["product_id"]}},
    {"name": "apply_promo_code", "description": "Validate promo code, calculate discount.", "parameters": {"type": "object", "properties": {"code": {"type": "string"}, "subtotal": {"type": "number"}}, "required": ["code", "subtotal"]}},
    {"name": "execute_checkout", "description": "Complete purchase. Only call after user confirms.", "parameters": {"type": "object", "properties": {"product_id": {"type": "string"}, "payment_method": {"type": "string"}, "promo_code": {"type": "string"}}, "required": ["product_id"]}},
]
