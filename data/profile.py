import pandas as pd
import requests

API_KEY = "VtAVso12ri2MGssDXC9N3FfS16OynfHO"
BASE_URL = "https://financialmodelingprep.com/stable"

TICKERS = ["AAPL", "MSFT", "NFLX", "AMZN", "META", "TSLA", "NVDA"]

all_data = []

for i in TICKERS:
    url = f"{BASE_URL}/profile?symbol={i}&apikey={API_KEY}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print(data,"\n"*6)
        
        if len(data) > 0:
            all_data.append(data[0])   # take first object
    else:
        print(f"Error for {i}")

# Convert to DataFrame
df = pd.DataFrame(all_data)
df["_id"] = range(1, len(df) + 1)

# Save to CSV (same format as your file)
df.to_csv("data/profile.csv", index=False)

print(df.head())