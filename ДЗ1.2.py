import random


def get_ticket_numbers(min_num: int, max_num: int, quantity: int) -> list[int]:
    """
    Генерує відсортований список унікальних випадкових чисел для лотерейного квитка.

    Параметри:
        min_num (int): Мінімальне можливе число у наборі (не менше 1).
        max_num (int): Максимальне можливе число у наборі (не більше 1000).
        quantity (int): Кількість чисел, які потрібно вибрати.

    Повертає:
        list[int]: Відсортований список унікальних випадкових чисел,
                   або порожній список [], якщо параметри некоректні.
    """
    # Перевіряємо, чи всі параметри є цілими числами (і не булевими True/False)
    if not all(isinstance(x, int) and not isinstance(x, bool) for x in (min_num, max_num, quantity)):
        return []

    # Перевіряємо межі діапазону та коректність quantity
    # (кількість чисел не може перевищувати кількість доступних чисел у діапазоні)
    if (
        min_num < 1
        or max_num > 1000
        or min_num > max_num
        or not (1 <= quantity <= (max_num - min_num + 1))
    ):
        return []

    # random.sample одразу обирає вказану кількість унікальних чисел без повторень
    numbers = random.sample(range(min_num, max_num + 1), quantity)

    # Повертаємо відсортований список
    return sorted(numbers)


if __name__ == "__main__":
    lottery_numbers = get_ticket_numbers(1, 49, 6)
    print("Ваші лотерейні числа:", lottery_numbers)