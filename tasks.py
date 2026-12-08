import time
from concurrent.futures import ProcessPoolExecutor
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
    """Возвращает первые limit значений генератора модулей."""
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
    """Возвращает список из count сгенерированных паролей."""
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
    """Извлекает первые 3 произведения с помощью функции next()."""
    iterator = pairwise_multiply(list1, list2)
    result = []
    for _ in range(3):
        try:
            result.append(next(iterator))
        except StopIteration:
            raise ValueError("Для получения 3 значений в обоих списках должно быть минимум 3 элемента.")
    return result


# --- Уровень Well-done: Параллельная генерация ---

def _generate_chunk(chunk_size: int, length: int) -> List[str]:
    """Вспомогательная функция для генерации пачки паролей в отдельном процессе."""
    gen = password_generator(length)
    return list(islice(gen, chunk_size))


def parallel_password_generator(total_count: int, length: int = 12, workers: int = 4) -> Generator[str, None, None]:
    """Многопроцессный генератор паролей для обхода GIL."""
    chunk_size = max(1, total_count // workers)
    chunks = [chunk_size] * workers
    remainder = total_count % workers
    if remainder:
        chunks.append(remainder)

    with ProcessPoolExecutor(max_workers=workers) as executor:
        futures = [executor.submit(_generate_chunk, c, length) for c in chunks]
        for future in futures:
            for pwd in future.result():
                yield pwd


def benchmark_passwords(count: int = 200_000, length: int = 12) -> dict:
    """Сравнение времени обычного и параллельного генераторов."""
    start_seq = time.perf_counter()
    _ = list(islice(password_generator(length), count))
    time_seq = time.perf_counter() - start_seq

    start_par = time.perf_counter()
    _ = list(parallel_password_generator(count, length))
    time_par = time.perf_counter() - start_par

    speedup = time_seq / time_par if time_par > 0 else 0
    return {
        "sequential_sec": round(time_seq, 4),
        "parallel_sec": round(time_par, 4),
        "speedup": round(speedup, 2)
    }
