from datetime import datetime


def get_days_from_today(date_str: str) -> int | None:
    """
    Розраховує кількість днів між заданою датою та поточною датою.

    Параметри:
        date_str (str): Рядок із датою у форматі 'РРРР-ММ-ДД'.

    Повертає:
        int: Кількість днів від заданої дати до поточної (від'ємне число, якщо дата в майбутньому).
        None: Якщо формат вхідних даних некоректний.
    """
    try:
        target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        today_date = datetime.today().date()
        return (today_date - target_date).days
    except (ValueError, TypeError):
        print(f"Помилка: '{date_str}' має неправильний формат. Введіть дату як РРРР-ММ-ДД.")
        return None


if __name__ == "__main__":
    user_input = input("Введіть дату у форматі РРРР-ММ-ДД: ")
    result = get_days_from_today(user_input)
    if result is not None:
        print(f"Різниця у днях: {result}")