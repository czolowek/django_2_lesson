# main.py
from data import user_data
from utils import calculate_age, format_date
from server import run_server

# Обчислюємо вік і формат дати
user_data["age"] = calculate_age(user_data["birth_date"])
user_data["birth_date"] = format_date(user_data["birth_date"])

# Завантажуємо HTML шаблон
with open("index.html", "r", encoding="utf-8") as f:
    html_template = f.read()

# Запуск
if __name__ == "__main__":
    run_server("localhost", 8080, html_template, user_data)
