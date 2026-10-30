import time
from collections import Counter

def merge_carts_basic(cart1, cart2):
    res = {}
    for k, v in cart1.items():
        res[k] = v
    for k, v in cart2.items():
        if k in res:
            res[k] += v
        else:
            res[k] = v
    return res

def merge_carts_get(cart1, cart2):
    res = cart1.copy()
    for k, v in cart2.items():
        res[k] = res.get(k, 0) + v
    return res

def merge_carts_counter(cart1, cart2):
    c = Counter(cart1)
    c.update(cart2)
    return dict(c)

if __name__ == "__main__":
    N = 1_000_000
    print(f"Генерация тестовых корзин на {N} позиций...")
    
    # Создаем две большие корзины со значительным пересечением ключей
    cart1 = {f"item_{i}": (i % 10) + 1 for i in range(N)}
    cart2 = {f"item_{i}": (i % 5) + 1 for i in range(int(N * 0.5), int(N * 1.5))}
    
    print("Запуск тестов...\n")

    t0 = time.perf_counter()
    r1 = merge_carts_basic(cart1, cart2)
    time1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    r2 = merge_carts_get(cart1, cart2)
    time2 = time.perf_counter() - t0

    t0 = time.perf_counter()
    r3 = merge_carts_counter(cart1, cart2)
    time3 = time.perf_counter() - t0

    print(f"Метод 1 (Базовый)    | Уникальных товаров: {len(r1)} | Время: {time1:.3f} сек")
    print(f"Метод 2 (Метод .get) | Уникальных товаров: {len(r2)} | Время: {time2:.3f} сек")
    print(f"Метод 3 (Counter)    | Уникальных товаров: {len(r3)} | Время: {time3:.3f} сек")