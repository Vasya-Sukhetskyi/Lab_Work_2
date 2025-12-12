import sys

def is_prime(num):
    """Перевіряє, чи є число простим"""
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

print("=== Програма пошуку простих чисел ===")

try:
    # Вводимо числа
    a = int(input("Введіть перше число: "))
    b = int(input("Введіть друге число: "))

    # Знаходимо менше і більше, щоб цикл працював правильно
    start = min(a, b)
    end = max(a, b)

    print(f"Прості числа між {start} та {end}:")
    
    found_numbers = []
    for number in range(start, end + 1):
        if is_prime(number):
            found_numbers.append(str(number))
    
    if found_numbers:
        print(", ".join(found_numbers))
    else:
        print("Простих чисел не знайдено.")

except ValueError:
    print("Помилка! Введіть цілі числа.")