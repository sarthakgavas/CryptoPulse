
import os
import requests
import pandas as pd

from dotenv import load_dotenv

# ---------------------------------
# 1. Load API credentials
# ---------------------------------

load_dotenv()

API_KEY = os.getenv("COINGECKO_API_KEY")

if not API_KEY:
    raise ValueError("CoinGecko API key not found in .env file")

# ---------------------------------
# 2. Define API endpoint
# ---------------------------------

url = "https://api.coingecko.com/api/v3/coins/markets"

# ---------------------------------
# 3. Define request parameters
# ---------------------------------

params = {
    "vs_currency": "usd",
    "ids": "bitcoin,ethereum,solana,binancecoin,ripple",
    "order": "market_cap_desc",
    "per_page": 5,
    "page": 1,
    "sparkline": "false"
}

# ---------------------------------
# 4. Set API authentication
# ---------------------------------

headers = {
    "x-cg-demo-api-key": API_KEY,
    "accept": "application/json"
}

# ---------------------------------
# 5. Send API request
# ---------------------------------

print("Connecting to CoinGecko API...")

response = requests.get(
    url,
    params=params,
    headers=headers,
    timeout=30
)

response.raise_for_status()

# ---------------------------------
# 6. Convert JSON to Python data
# ---------------------------------

data = response.json()

# ---------------------------------
# 7. Convert data into DataFrame
# ---------------------------------

df = pd.DataFrame(data)

# Select useful columns
columns = [
    "id",
    "symbol",
    "name",
    "current_price",
    "market_cap",
    "total_volume",
    "price_change_percentage_24h",
    "last_updated"
]

df = df[columns]

# ---------------------------------
# 8. Save data to CSV
# ---------------------------------

os.makedirs("data/raw", exist_ok=True)

df.to_csv(
    "data/raw/crypto_market_snapshot.csv",
    index=False
)

# ---------------------------------
# 9. Display results
# ---------------------------------

print("\nData collection successful!")

print(df.to_string(index=False))

print("\nTotal cryptocurrencies:", len(df))

print("\nFile saved successfully!")
