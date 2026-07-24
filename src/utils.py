import os
from datetime import datetime

import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")


def get_currency_rate(currency: str):

    response = requests.get(
        "https://www.alphavantage.co/query",
        params={
            "function": "CURRENCY_EXCHANGE_RATE",
            "from_currency": currency,
            "to_currency": "RUB",
            "apikey": API_KEY,
        },
        timeout=10,
    )

    if not response.ok:
        raise RuntimeError(f"Alpha Vantage returned HTTP {response.status_code}")

    data = response.json()
    return {
        "currency": currency,
        "rate": data["Realtime Currency Exchange Rate"]["5. Exchange Rate"],
    }


def get_stock_price(symbol):
    response = requests.get(
        "https://www.alphavantage.co/query",
        params={"function": "GLOBAL_QUOTE", "symbol": symbol, "apikey": API_KEY},
        timeout=10,
    )

    if not response.ok:
        raise RuntimeError(f"Alpha Vantage returned HTTP {response.status_code}")

    data = response.json()

    return {
        "stock": symbol,
        "price": data["Global Quote"]["05. price"],
    }


def load_operations():
    df = pd.read_excel("data/operations.xlsx")

    df["Дата операции"] = pd.to_datetime(
        df["Дата операции"],
        dayfirst=True,
    )

    return df


def get_period(df, date_string: str):

    current = datetime.strptime(date_string, "%Y-%m-%d %H:%M:%S")

    start = current.replace(day=1, hour=0, minute=0, second=0)

    return df[(df["Дата операции"] >= start) & (df["Дата операции"] <= current)]


def greeting(dt):

    hour = dt.hour

    if 5 <= hour < 12:
        return "Доброе утро"

    if 12 <= hour < 18:
        return "Добрый день"

    if 18 <= hour < 23:
        return "Добрый вечер"

    return "Доброй ночи"
