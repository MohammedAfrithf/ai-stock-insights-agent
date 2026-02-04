import requests
import os
from dotenv import load_dotenv
load_dotenv()

ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")


def get_stock_price(symbol: str) -> str:
    """
    Fetches latest stock price data for a given symbol.
    """
    url = "https://www.alphavantage.co/query"
    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": symbol,
        "apikey": ALPHA_VANTAGE_API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "Global Quote" not in data:
        return "Stock data not available."

    quote = data["Global Quote"]

    return f"""
    Stock: {symbol}
    Price: {quote.get("05. price")}
    Change: {quote.get("09. change")}
    Change Percent: {quote.get("10. change percent")}
    """


def get_stock_news(company: str) -> str:
    """
    Fetches recent news headlines related to a company.
    """
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": company,
        "apiKey": os.getenv("NEWS_API_KEY"),
        "language": "en",
        "pageSize": 3
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "articles" not in data:
        return "No recent news found."

    headlines = [
        f"- {article['title']}"
        for article in data["articles"]
    ]

    return "Recent news:\n" + "\n".join(headlines)
