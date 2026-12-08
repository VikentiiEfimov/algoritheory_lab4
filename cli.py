from tasks import get_first_abs_values, get_passwords, get_first_three_products


def main():
    try:
        print("--- Задание 1: Модули чисел ---")
        a = int(input("Введите a: "))
        b = int(input("Введите b (a < b): "))
        print("Результат:", get_first_abs_values(a, b))

        print("\n--- Задание 2: Генератор паролей ---")
        print("5 паролей:", get_passwords(5, 12))

        print("\n--- Задание 3: Попарное перемножение ---")
        l1 = list(map(int, input("Список 1 через пробел: ").split()))
        l2 = list(map(int, input("Список 2 через пробел: ").split()))
        print("Первые 3 произведения:", get_first_three_products(l1, l2))
    except Exception as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()

    