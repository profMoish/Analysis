from views import home_page
from utils import load_operations
from services import search_transactions
from reposrts import spending_by_category

# 1. Веб-страницы. Главная. Генерация JSON из view
page = home_page(
        "2021-12-21 10:30:00"
    )
print(page)


# 2. Сервисы. Простой поиск.
df = load_operations()
result = search_transactions(
    df,
    "Пополнение через Газпромбанк",
)
print(result)

# 3. Отчеты. Траты по категории
spending = spending_by_category(df, 'Каршеринг','31.12.2021')
print(spending)