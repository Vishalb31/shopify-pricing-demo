from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Crucial: Enable CORS so your Shopify storefront can talk to this local server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, this would be restricted to your Shopify domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define the expected data structure from Shopify
class PriceRequest(BaseModel):
    zip_code: str
    product_id: str = None # Optional, just in case we want to scale it later

@app.post("/get_price")
async def get_price(request: PriceRequest):
    # The hardcoded pricing rules requested in the assignment
    pricing_rules = {
        "75028": "1,499",
        "10001": "1,699",
        "90210": "1,799"
    }

    # A fallback price if they test a random ZIP code
    default_price = "1,999"

    # Fetch the price based on ZIP, or default if not found
    price = pricing_rules.get(request.zip_code, default_price)

    return {
        "status": "success", 
        "zip_code": request.zip_code, 
        "price": price
    }