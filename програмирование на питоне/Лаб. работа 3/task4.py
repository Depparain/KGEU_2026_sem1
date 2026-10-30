import time
from collections import Counter

# ==============================================================================
# Задача 4 (исходный файл: laba1.12rukami.py)
# 1. Метод одногруппника (оригинальный код)
# ==============================================================================
def merge_baskets_peer(basket1, basket2):
    """
    Метод одногруппника:
    Копирует первую корзину, затем перебирает элементы второй и через if-else
    проверяет наличие ключа, выполняя сложение или присваивание.
    """
    merged = basket1.copy()

    for item, count in basket2.items():
        if item in merged:
            merged[item] += count
        else:
            merged[item] = count

    return merged


# ==============================================================================
# 2. Оптимизированный метод (улучшенная версия)
# ==============================================================================
# Слабые места исходного кода:
# 1. Двойной поиск по хеш-таблице: сначала проверка `if item in merged`,
#    а затем повторное обращение по ключу `merged[item] += count`.
# 2. Избыточное ветвление if-else внутри цикла.
#
# Мягкая оптимизация (сохраняя словарь):
# Использование метода dict.get(key, 0) для объединения в одно действие
# без дублирования хеширования ключа при наличии совпадений.
# Также доступен питоничный подход через collections.Counter.

def merge_baskets_optimized(basket1, basket2):
    """
    Оптимизированный метод (.get):
    Устраняет двойное обращение по ключу и упрощает код за счет .get(item, 0).
    """
    merged = basket1.copy()
    for item, count in basket2.items():
        merged[item] = merged.get(item, 0) + count
    return merged


def merge_baskets_counter(basket1, basket2):
    """
    Альтернативный питоничный метод (collections.Counter):
    Использует специализированную структуру данных для счетчиков.
    """
    c = Counter(basket1)
    c.update(basket2)
    return dict(c)


# ==============================================================================
# 3. Замер времени и тестирование (в стиле Лабораторной №1)
# ==============================================================================
if __name__ == "__main__":
    N = 600_000
    print(f"Генерация тестовых корзин по {N} позиций...")

    cart1 = {f"item_{i}": (i % 10) + 1 for i in range(N)}
    cart2 = {f"item_{i}": (i % 5) + 1 for i in range(int(N * 0.4), int(N * 1.4))}

    print("Запуск тестов...\n")

    # Метод 1: Одногруппник (if-else)
    t0 = time.perf_counter()
    r1 = merge_baskets_peer(cart1, cart2)
    time1 = time.perf_counter() - t0

    # Метод 2: Оптимизированный (.get)
    t0 = time.perf_counter()
    r2 = merge_baskets_optimized(cart1, cart2)
    time2 = time.perf_counter() - t0

    # Метод 3: Counter
    t0 = time.perf_counter()
    r3 = merge_baskets_counter(cart1, cart2)
    time3 = time.perf_counter() - t0

    print(f"Результаты идентичны: {r1 == r2 == r3}")
    print(f"Метод 1 (Одногруппник: if-else) | Товаров: {len(r1)} | Время: {time1:.4f} сек")
    print(f"Метод 2 (Оптимизация: .get)     | Товаров: {len(r2)} | Время: {time2:.4f} сек")
    print(f"Метод 3 (Питоничный: Counter)   | Товаров: {len(r3)} | Время: {time3:.4f} сек")
