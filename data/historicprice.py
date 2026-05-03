import yfinance as yf
import pandas as pd

TICKERS = ["AAPL", "MSFT", "NFLX", "AMZN", "META", "TSLA", "NVDA"]
START_DATE = "2022-12-31"

def get_prices():
    print("Downloading Historical Prices...")
    all_data = []
    
    for ticker in TICKERS:
        try:
            df = yf.Ticker(ticker).history(start=START_DATE)
            if not df.empty:
                df.reset_index(inplace=True)
                df.rename(columns={'Date': 'date'}, inplace=True)
                df['date'] = pd.to_datetime(df['date']).dt.tz_localize(None).dt.date
                df.insert(0, 'symbol', ticker) 
                all_data.append(df)
        except Exception as e:
            print(f"Error on {ticker}: {e}")

    if all_data:
        pd.concat(all_data, ignore_index=True).to_csv("data/historicprices.csv", index=False)
        print("Saved prices.csv")

if __name__ == "__main__":
    get_prices()