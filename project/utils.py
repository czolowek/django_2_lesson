# utils.py
import datetime

def calculate_age(birth_date_str: str) -> int:
    birth_date = datetime.datetime.strptime(birth_date_str, "%Y-%m-%d").date()
    today = datetime.date.today()
    return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))

def format_date(birth_date_str: str) -> str:
    birth_date = datetime.datetime.strptime(birth_date_str, "%Y-%m-%d").date()
    return birth_date.strftime("%d.%m.%Y")
