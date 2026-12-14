import re


def normalize_phone(phone_number: str) -> str:
    """
    Нормалізує телефонний номер до стандартного міжнародного формату '+380XXXXXXXXX'.

    Параметри:
        phone_number (str): Рядок із телефонним номером у довільному форматі.

    Повертає:
        str: Нормалізований номер телефону у форматі '+380...' або порожній рядок '',
             якщо вхідні дані некоректні.
    """
    # Перевіряємо, що передано саме рядок
    if not isinstance(phone_number, str):
        return ""

    # Видаляємо всі символи, крім цифр та знаку '+'
    cleaned = re.sub(r"[^\d+]", "", phone_number)

    # Якщо '+' стоїть не на початку або зустрічається кілька разів — номер некоректний
    if "+" in cleaned and not cleaned.startswith("+"):
        return ""
    if cleaned.count("+") > 1:
        return ""

    # Витягуємо лише цифри для зручної перевірки довжини та префікса
    digits = re.sub(r"\D", "", cleaned)

    # Перевіряємо стандартні формати українських номерів та формуємо результат
    if cleaned.startswith("+"):
        # Якщо вже є '+', перевіряємо, чи це український формат (12 цифр, починається з 380)
        # або інший валідний міжнародний номер (зазвичай від 10 до 15 цифр)
        if digits.startswith("380") and len(digits) == 12:
            return f"+{digits}"
        if not digits.startswith("38") and 10 <= len(digits) <= 15:
            return f"+{digits}"
        return ""

    # Якщо '+' на початку немає:
    if digits.startswith("380") and len(digits) == 12:
        return f"+{digits}"
    if digits.startswith("0") and len(digits) == 10:
        return f"+38{digits}"

    # Якщо номер занадто короткий, занадто довгий або не відповідає формату
    return ""


if __name__ == "__main__":
    raw_numbers = [
        "067\t123 4567",
        "(095) 234-5678\n",
        "+380 44 123 4567",
        "380501234567",
        "+38(050)123-32-34",
        "0503451234",
        "(050)8889900",
        "38050-111-22-22",
        "38050 111 22 11   ",
    ]

    sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
    print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)