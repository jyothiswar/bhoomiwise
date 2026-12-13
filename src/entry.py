from urllib.parse import parse_qs, urlparse

from workers import Response, WorkerEntrypoint


DEMO_PROPERTIES = {
    "560001": [
        {"title": "Sunny 2 BHK apartment", "locality": "Richmond Town, Bengaluru", "intent": "buy", "price": 12500000, "bedrooms": 2, "area": 1150, "distance": 1.2},
        {"title": "Bright 1 BHK apartment", "locality": "Ulsoor, Bengaluru", "intent": "rent", "price": 42000, "bedrooms": 1, "area": 650, "distance": 2.4},
    ],
    "110001": [
        {"title": "Central 2 BHK apartment", "locality": "Barakhamba Road, New Delhi", "intent": "buy", "price": 18500000, "bedrooms": 2, "area": 1200, "distance": 1.4},
        {"title": "Furnished 1 BHK apartment", "locality": "Connaught Place, New Delhi", "intent": "rent", "price": 46000, "bedrooms": 1, "area": 700, "distance": 2.1},
    ],
    "400001": [
        {"title": "Compact 1 BHK apartment", "locality": "Fort, Mumbai", "intent": "buy", "price": 21000000, "bedrooms": 1, "area": 620, "distance": 0.9},
        {"title": "Sea-breeze 2 BHK apartment", "locality": "Marine Lines, Mumbai", "intent": "rent", "price": 95000, "bedrooms": 2, "area": 1000, "distance": 2.2},
    ],
    "600001": [
        {"title": "Comfortable 2 BHK apartment", "locality": "George Town, Chennai", "intent": "buy", "price": 7800000, "bedrooms": 2, "area": 1050, "distance": 1.1},
        {"title": "Ready-to-move 1 BHK apartment", "locality": "Royapuram, Chennai", "intent": "rent", "price": 18000, "bedrooms": 1, "area": 600, "distance": 2.5},
    ],
    "700001": [
        {"title": "Heritage 2 BHK apartment", "locality": "B.B.D. Bagh, Kolkata", "intent": "buy", "price": 9200000, "bedrooms": 2, "area": 1100, "distance": 1.3},
        {"title": "Bright 1 BHK apartment", "locality": "Burrabazar, Kolkata", "intent": "rent", "price": 16000, "bedrooms": 1, "area": 570, "distance": 2.0},
    ],
}


class Default(WorkerEntrypoint):
    async def fetch(self, request):
        parsed = urlparse(request.url)
        if parsed.path == "/api/properties":
            params = parse_qs(parsed.query)
            pincode = params.get("pincode", [""])[0].strip()
            intent = params.get("intent", ["both"])[0]
            if len(pincode) != 6 or not pincode.isascii() or not pincode.isdigit():
                return Response.json({"error": "Enter a valid 6-digit Indian PIN code."}, status=400)
            if intent not in ("buy", "rent", "both"):
                return Response.json({"error": "Choose buy, rent, or both."}, status=400)

            listings = DEMO_PROPERTIES.get(pincode, [])
            if intent != "both":
                listings = [listing for listing in listings if listing["intent"] == intent]
            return Response.json({
                "pincode": pincode,
                "radiusKm": 5,
                "dataMode": "demo",
                "properties": [{**listing, "pincode": pincode} for listing in listings],
            })

        return await self.env.ASSETS.fetch(request)

