from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from json import dumps
from pathlib import Path
from urllib.parse import parse_qs, urlparse
import os


ROOT = Path(__file__).resolve().parent
DEMO_PROPERTIES = {
    "560001": [
        {"title": "Sunny 2 BHK apartment", "locality": "Richmond Town, Bengaluru", "intent": "buy", "price": 12500000, "bedrooms": 2, "area": 1150, "distance": 1.2},
        {"title": "Bright 1 BHK apartment", "locality": "Ulsoor, Bengaluru", "intent": "rent", "price": 42000, "bedrooms": 1, "area": 650, "distance": 2.4},
        {"title": "Family 3 BHK apartment", "locality": "Vasanth Nagar, Bengaluru", "intent": "buy", "price": 24800000, "bedrooms": 3, "area": 1720, "distance": 3.1},
        {"title": "Furnished 2 BHK apartment", "locality": "Indiranagar, Bengaluru", "intent": "rent", "price": 78000, "bedrooms": 2, "area": 1100, "distance": 4.7},
    ],
    "110001": [
        {"title": "Central 2 BHK apartment", "locality": "Barakhamba Road, New Delhi", "intent": "buy", "price": 18500000, "bedrooms": 2, "area": 1200, "distance": 1.4},
        {"title": "Furnished 1 BHK apartment", "locality": "Connaught Place, New Delhi", "intent": "rent", "price": 46000, "bedrooms": 1, "area": 700, "distance": 2.1},
        {"title": "Spacious 3 BHK apartment", "locality": "Lodhi Colony, New Delhi", "intent": "buy", "price": 32000000, "bedrooms": 3, "area": 1800, "distance": 3.6},
        {"title": "Well-lit 2 BHK apartment", "locality": "Karol Bagh, New Delhi", "intent": "rent", "price": 52000, "bedrooms": 2, "area": 980, "distance": 4.8},
    ],
    "400001": [
        {"title": "Compact 1 BHK apartment", "locality": "Fort, Mumbai", "intent": "buy", "price": 21000000, "bedrooms": 1, "area": 620, "distance": 0.9},
        {"title": "Sea-breeze 2 BHK apartment", "locality": "Marine Lines, Mumbai", "intent": "rent", "price": 95000, "bedrooms": 2, "area": 1000, "distance": 2.2},
        {"title": "Renovated 2 BHK apartment", "locality": "Colaba, Mumbai", "intent": "buy", "price": 38500000, "bedrooms": 2, "area": 1180, "distance": 3.4},
        {"title": "Furnished 1 BHK apartment", "locality": "Churchgate, Mumbai", "intent": "rent", "price": 72000, "bedrooms": 1, "area": 640, "distance": 4.1},
    ],
    "600001": [
        {"title": "Comfortable 2 BHK apartment", "locality": "George Town, Chennai", "intent": "buy", "price": 7800000, "bedrooms": 2, "area": 1050, "distance": 1.1},
        {"title": "Ready-to-move 1 BHK apartment", "locality": "Royapuram, Chennai", "intent": "rent", "price": 18000, "bedrooms": 1, "area": 600, "distance": 2.5},
        {"title": "Family 3 BHK apartment", "locality": "Egmore, Chennai", "intent": "buy", "price": 14200000, "bedrooms": 3, "area": 1550, "distance": 3.2},
        {"title": "Furnished 2 BHK apartment", "locality": "Triplicane, Chennai", "intent": "rent", "price": 32000, "bedrooms": 2, "area": 950, "distance": 4.6},
    ],
    "700001": [
        {"title": "Heritage 2 BHK apartment", "locality": "B.B.D. Bagh, Kolkata", "intent": "buy", "price": 9200000, "bedrooms": 2, "area": 1100, "distance": 1.3},
        {"title": "Bright 1 BHK apartment", "locality": "Burrabazar, Kolkata", "intent": "rent", "price": 16000, "bedrooms": 1, "area": 570, "distance": 2.0},
        {"title": "Spacious 3 BHK apartment", "locality": "Park Street, Kolkata", "intent": "buy", "price": 17800000, "bedrooms": 3, "area": 1650, "distance": 3.5},
        {"title": "Furnished 2 BHK apartment", "locality": "Esplanade, Kolkata", "intent": "rent", "price": 28000, "bedrooms": 2, "area": 920, "distance": 4.4},
    ],
}


class BhoomiwiseHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        request = urlparse(self.path)
        if request.path == "/api/properties":
            params = parse_qs(request.query)
            pincode = params.get("pincode", [""])[0].strip()
            intent = params.get("intent", ["both"])[0]
            if len(pincode) != 6 or not pincode.isascii() or not pincode.isdigit():
                self.send_json({"error": "Enter a valid 6-digit Indian PIN code."}, status=400)
                return
            if intent not in ("buy", "rent", "both"):
                self.send_json({"error": "Choose buy, rent, or both."}, status=400)
                return

            properties = DEMO_PROPERTIES.get(pincode, [])
            if intent != "both":
                properties = [
                    property_listing
                    for property_listing in properties
                    if property_listing["intent"] == intent
                ]
            self.send_json(
                {
                    "pincode": pincode,
                    "radiusKm": 5,
                    "dataMode": "demo",
                    "properties": [
                        {**property_listing, "pincode": pincode}
                        for property_listing in properties
                    ],
                }
            )
            return

        if request.path in ("/", "/index.html"):
            self.send_file(ROOT / "index.html", "text/html; charset=utf-8")
            return

        self.send_error(404, "Not found")

    def send_json(self, payload, status=200):
        body = dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_file(self, path, content_type):
        body = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format_string, *args):
        print(f"{self.address_string()} - {format_string % args}")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer(("127.0.0.1", port), BhoomiwiseHandler)
    print(f"Bhoomiwise demo listening on http://127.0.0.1:{port}")
    server.serve_forever()

