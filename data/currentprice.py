import yfinance as yf
import pandas as pd
import time
from datetime import datetime

TICKERS = ["AAPL", "MSFT", "NFLX", "AMZN", "META", "TSLA", "NVDA"]

while True:
    data = []

    for ticker in TICKERS:
        try:
            stock = yf.Ticker(ticker)
            price = stock.history(period="1d", interval="1m")["Close"].iloc[-1]

            data.append({
                "Ticker": ticker,
                "Current Price": price,
                "Timestamp": datetime.now()
            })

        except Exception as e:
            print(f"Error fetching {ticker}: {e}")

    df = pd.DataFrame(data)

    # overwrite CSV each time
    df.to_csv("data/currentPrice.csv", index=False)

    print(df)

    # wait before next update (adjust this)
    time.sleep(5)  # 5 seconds