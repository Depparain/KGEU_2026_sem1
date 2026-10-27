import time
import random
from collections import defaultdict

def group_cats_list(data):
    grouped = []
    for c, a, f, l in data:
        owner = (f, l)
        found = False
        for entry in grouped:
            if entry[0] == owner:
                entry[1].append((c, a))
                found = True
                break
        if not found:
            grouped.append((owner, [(c, a)]))
    return grouped

def group_cats_dict(data):
    grouped = {}
    for c, a, f, l in data:
        owner = (f, l)
        if owner not in grouped: grouped[owner] = []
        grouped[owner].append((c, a))
    return grouped

def group_cats_defaultdict(data):
    grouped = defaultdict(list)
    for c, a, f, l in data:
        grouped[(f, l)].append((c, a))
    return grouped

if __name__ == "__main__":
    N_RECORDS = 50_000
    print(f"Генерация базы данных на {N_RECORDS} записей...")
    
    owners = [(f"Имя{i}", f"Фамилия{i}") for i in range(1000)] # 1000 уникальных владельцев
    data = [(f"Кот{i}", random.randint(1, 15), *random.choice(owners)) for i in range(N_RECORDS)]
    
    print("Запуск тестов...\n")

    t0 = time.perf_counter()
    r1 = group_cats_list(data)
    time1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    r2 = group_cats_dict(data)
    time2 = time.perf_counter() - t0

    t0 = time.perf_counter()
    r3 = group_cats_defaultdict(data)
    time3 = time.perf_counter() - t0

    print(f"Метод 1 (Список)      | Групп: {len(r1)} | Время: {time1:.3f} сек")
    print(f"Метод 2 (Словарь)     | Групп: {len(r2)} | Время: {time2:.3f} сек")
    print(f"Метод 3 (defaultdict) | Групп: {len(r3)} | Время: {time3:.3f} сек")