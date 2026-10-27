import time
from itertools import groupby

def get_unique_basic(nums):
    if not nums: return []
    res = [nums[0]]
    for i in range(1, len(nums)):
        if nums[i] != res[-1]:
            res.append(nums[i])
    return res

def get_unique_pythonic(nums):
    return list(dict.fromkeys(nums))

def get_unique_optimized(nums):
    return [k for k, _ in groupby(nums)]

if __name__ == "__main__":
    N = 15_000_000
    print(f"Генерация массива из {N} отсортированных элементов...")
    
    # Создаем массив, где каждое число повторяется 100 раз
    # Пример: [0, 0... 1, 1... 2, 2...]
    nums = [i // 100 for i in range(N)]
    
    print("Запуск тестов...\n")

    # Метод 1: В лоб
    t0 = time.perf_counter()
    res1 = get_unique_basic(nums)
    time1 = time.perf_counter() - t0

    # Метод 2: Dict
    t0 = time.perf_counter()
    res2 = get_unique_pythonic(nums)
    time2 = time.perf_counter() - t0

    # Метод 3: groupby
    t0 = time.perf_counter()
    res3 = get_unique_optimized(nums)
    time3 = time.perf_counter() - t0

    print(f"Метод 1 (Базовый)  | Найдено уникальных: {len(res1)} | Время: {time1:.3f} сек")
    print(f"Метод 2 (Dict)     | Найдено уникальных: {len(res2)} | Время: {time2:.3f} сек")
    print(f"Метод 3 (groupby)  | Найдено уникальных: {len(res3)} | Время: {time3:.3f} сек")