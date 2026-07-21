import pandas as pd



def save_report(func=None, *, filename=None):

    def decorator(function):

        def wrapper(*args, **kwargs):

            result = function(*args, **kwargs)

            file_name = filename or "report.txt"

            with open(file_name, "w", encoding="utf-8") as file:
                file.write(str(result))

            return result

        return wrapper

    if func is not None:
        return decorator(func)

    return decorator



@save_report(filename="category_report.txt")
def spending_by_category(
    df: pd.DataFrame,
    category: str,
    date: str | None = None,
) -> dict:

    if date is None:
        end_date = pd.Timestamp.now()
    else:
        end_date = pd.to_datetime(
            date,
            dayfirst=True,
        )

    start_date = end_date - pd.DateOffset(months=3)

    filtered_df = df[
        (df["Дата операции"] >= start_date)
        & (df["Дата операции"] <= end_date)
        & (
            df["Категория"].str.lower()
            == category.lower()
        )
    ]

    total_spent = float(abs(
        filtered_df["Сумма платежа"].sum()
    ))

    return {
        "category": category,
        "start_date": start_date.strftime(
            "%Y-%m-%d"
        ),
        "end_date": end_date.strftime(
            "%Y-%m-%d"
        ),
        "total_spent": round(
            total_spent,
            2,
        ),
    }


