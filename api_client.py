import os

import requests


url = "https://www.alphavantage.co/query"

def get_stock_data(symbol):
    api_key = os.getenv("ALPHAVANTAGE_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Set the ALPHAVANTAGE_API_KEY environment variable before fetching stock data."
        )

    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "apikey": api_key
    }
    data = requests.get(url, params=params, timeout=30).json()
    series = data.get("Time Series (Daily)")

    if series:
        latest_date = max(series.keys())
        latest_data = series[latest_date]

        return {
            "date": latest_date,
            "open": latest_data["1. open"],
            "high": latest_data["2. high"],
            "low": latest_data["3. low"],
            "close": latest_data["4. close"],
            "volume": latest_data["5. volume"],
            "history": series
        }
    else:
        return None

def usd_to_inr():
    try:
        response = requests.get("https://api.exchangerate.host/latest?base=USD&symbols=INR", timeout=30)
        response.raise_for_status()
        data = response.json()
        return data["rates"]["INR"]
    except Exception as e:
        print(f"Error fetching USD to INR rate: {e}")
        return "N/A"


if __name__ == "__main__":
    symbol = "INFY.BSE"
    stock_data = get_stock_data(symbol)
    if stock_data:
        print(f"Company: {symbol}")
        print("Date:", stock_data["date"])
        print("Open:", stock_data["open"])
        print("High:", stock_data["high"])
        print("Low:", stock_data["low"])
        print("Close:", stock_data["close"])
        print("Volume:", stock_data["volume"])