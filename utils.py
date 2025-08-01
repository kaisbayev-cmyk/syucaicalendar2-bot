from datetime import datetime

def reduce_to_digit(n):
    while n > 9:
        n = sum(int(d) for d in str(n))
    return n

def calculate_numbers(birth_date_str, date=None):
    if date is None:
        date = datetime.now()

    birth_day, birth_month, _ = map(int, birth_date_str.split("."))
    current_year = date.year
    current_month = date.month
    current_day = date.day

    # Личный год
    total = birth_day + birth_month + sum(map(int, str(current_year)))
    personal_year = reduce_to_digit(total)

    # Личный месяц
    personal_month = reduce_to_digit(personal_year + current_month)

    # Личный день
    personal_day = reduce_to_digit(personal_month + current_day)

    return personal_year, personal_month, personal_day