from fastapi import FastAPI
from binance.client import Client
import pandas as pd
from ta.momentum import RSIIndicator

app = FastAPI()
client = Client()

@app.get("/signal")
def signal():
    klines = client.get_klines(symbol="BTCUSDT", interval="1m", limit=100)

    df = pd.DataFrame(klines, columns=[
        "time","open","high","low","close","volume",
        "close_time","qav","trades","taker_base","taker_quote","ignore"
    ])

    df["close"] = df["close"].astype(float)
    df["rsi"] = RSIIndicator(df["close"]).rsi()

    last = df.dropna().iloc[-1]

    if last["rsi"] < 30:
        return {"pair": "BTC", "signal": "CALL", "confidence": 72}

    elif last["rsi"] > 70:
        return {"pair": "BTC", "signal": "PUT", "confidence": 72}

    return {"pair": "BTC", "signal": "NEUTRO", "confidence": 50}
