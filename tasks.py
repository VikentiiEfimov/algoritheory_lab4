from itertools import islice
from random import choice
from string import ascii_lowercase, ascii_uppercase
from typing import Generator, Iterator, List


def abs_range_generator(a: int, b: int) -> Generator[int, None, None]:
    """Задание 1: Генератор модулей чисел в диапазоне [a; b] (где a < b)."""
    if not (isinstance(a, int) and isinstance(b, int)):
        raise TypeError("Границы диапазона должны быть целыми числами.")
    if a >= b:
        raise ValueError("Число 'a' должно быть строго меньше 'b'.")
    
    for num in range(a, b + 1):
        yield abs(num)


def get_first_abs_values(a: int, b: int, limit: int = 4) -> List[int]:
    gen = abs_range_generator(a, b)
    return list(islice(gen, limit))


def password_generator(length: int = 12) -> Generator[str, None, None]:
    """Задание 2: Бесконечный генератор случайных паролей."""
    if length <= 0:
        raise ValueError("Длина пароля должна быть положительным числом.")
    
    chars = ascii_lowercase + ascii_uppercase + "0123456789!?@#$*"
    while True:
        yield "".join(choice(chars) for _ in range(length))


def get_passwords(count: int = 5, length: int = 12) -> List[str]:
    if count < 0:
        raise ValueError("Количество паролей не может быть отрицательным.")
    gen = password_generator(length)
    return list(islice(gen, count))


def pairwise_multiply(list1: List[int], list2: List[int]) -> Iterator[int]:
    """Задание 3: Попарное перемножение элементов двух списков через zip и map."""
    if not all(isinstance(x, int) for x in list1 + list2):
        raise TypeError("Списки должны содержать только целые числа.")
    
    return map(lambda pair: pair[0] * pair[1], zip(list1, list2))


def get_first_three_products(list1: List[int], list2: List[int]) -> List[int]:
    iterator = pairwise_multiply(list1, list2)
    result = []
    for _ in range(3):
        try:
            result.append(next(iterator))
        except StopIteration:
            raise ValueError("Для получения 3 значений в обоих списках должно быть минимум 3 элемента.")
    return result

