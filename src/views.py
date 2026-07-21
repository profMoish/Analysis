from utils import (greeting,load_operations, get_period,
                   get_currency_rate, get_stock_price)

from datetime import datetime
import json
from time import sleep

def cards_info(df):

    result = []

    grouped = abs(df.groupby("Номер карты")["Сумма платежа"].sum())


    for card, total in grouped.items():

        result.append(
            {
                "last_digits": str(card),
                "total_spent": round(total, 2),
                "cashback": round(total / 100, 2),
            }
        )

    return result


def top_transactions(df):

    top = (
        df.sort_values(
            "Сумма платежа",
            ascending=False
        )
        .head(5)
    )

    result = []

    for _, row in top.iterrows():

        result.append(
            {
                "date": row["Дата операции"].strftime("%d.%m.%Y"),
                "amount": row["Сумма платежа"],
                "category": row["Категория"],
                "description": row["Описание"],
            }
        )

    return result


def home_page(date_string):

    df = load_operations()

    df = get_period(df, date_string)

    current = datetime.strptime(
        date_string,
        "%Y-%m-%d %H:%M:%S"
    )

    with open("user_settings.json", encoding="utf8") as f:
         settings = json.load(f)

    currencies = []

    for cur in settings["user_currencies"]:
        currencies.append(get_currency_rate(cur))
        sleep(1)


    stocks = []

    for stock in settings["user_stocks"]:
        stocks.append(get_stock_price(stock))
        sleep(1)


    response = {
        "greeting": greeting(current),
        "cards": cards_info(df),
        "top_transactions": top_transactions(df),
        "currency_rates": currencies,
        "stock_prices": stocks,
    }

    return json.dumps(
        response,
        ensure_ascii=False,
        indent=4,
    )