import requests
import sys

if len(sys.argv) != 2:
    sys.exit("Missing command-line argument")

try:
    quantity = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

try:
    response = requests.get("https://api.coincap.io/v2/assets/bitcoin")
    data = response.json()
    price_usd = float(data["data"]["priceUsd"])

    total = price_usd * quantity
    print(f"${total:,.4f}")
except requests.RequestException:
    sys.exit("API request failed")
