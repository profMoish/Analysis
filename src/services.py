import json

import pandas as pd


def contains_query(value: str, query: str) -> bool:
    """Проверяет наличие запроса в строке."""

    return query.lower() in str(value).lower()


def transaction_matches(row, query: str) -> bool:
    """Проверяет, подходит ли транзакция под запрос."""

    return (
        contains_query(row["Категория"], query)
        or contains_query(row["Описание"], query)
    )


def transaction_to_dict(row) -> dict:
    """Преобразует строку DataFrame в словарь."""

    return {
        "date": row["Дата операции"].strftime("%Y-%m-%d"),
        "amount": row["Сумма платежа"],
        "category": row["Категория"],
        "description": row["Описание"],
    }


def search_transactions(
    df: pd.DataFrame,
    query: str,
) -> str:

    transactions = list(
        map(
            transaction_to_dict,
            filter(
                lambda row: transaction_matches(row, query),
                (
                    row
                    for _, row in df.iterrows()
                ),
            ),
        )
    )

    return json.dumps(
        transactions,
        ensure_ascii=False,
        indent=4,
    )