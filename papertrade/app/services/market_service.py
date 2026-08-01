import yfinance as yf
from fastapi import HTTPException


def get_current_price(symbol: str) -> float:
    """
    Fetches the latest available price for a stock symbol.
    Uses yfinance, which is free and needs no API key — good for a demo project.
    Note: prices may be slightly delayed depending on the exchange.
    """
    ticker = yf.Ticker(symbol)
    data = ticker.history(period="1d")

    if data.empty:
        raise HTTPException(
            status_code=404,
            detail=f"Could not fetch price for symbol '{symbol}'. Check the ticker is correct.",
        )

    # Last row's closing price is the most recent available price
    latest_price = float(data["Close"].iloc[-1])
    return round(latest_price, 2)
