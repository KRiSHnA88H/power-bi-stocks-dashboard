import yfinance as yf
import pandas as pd

# List of stocks
symbols = ["AAPL", "AMZN", "META", "MSFT", "NFLX", "NVDA", "TSLA"]

data = []

for symbol in symbols:
    stock = yf.Ticker(symbol)
    
    try:
        rec = stock.recommendations
        
        if rec is None or rec.empty:
            continue
        
        # Take latest recommendation snapshot
        latest = rec.iloc[-1]
        
        strongBuy = latest.get("strongBuy", 0)
        buy = latest.get("buy", 0)
        hold = latest.get("hold", 0)
        sell = latest.get("sell", 0)
        strongSell = latest.get("strongSell", 0)
        
        # Consensus logic (simple)
        if strongBuy + buy > max(hold, sell + strongSell):
            consensus = "Buy"
        elif sell + strongSell > max(buy + strongBuy, hold):
            consensus = "Sell"
        else:
            consensus = "Hold"
        
        data.append({
            "buy": buy,
            "consensus": consensus,
            "hold": hold,
            "sell": sell,
            "strongBuy": strongBuy,
            "strongSell": strongSell,
            "symbol": symbol
        })
        
    except Exception as e:
        print(f"Error with {symbol}: {e}")

df = pd.DataFrame(data)


df = df[["buy", "consensus", "hold", "sell", "strongBuy", "strongSell", "symbol"]]
df.to_csv("data/consensus.csv",index=False)

print(df)