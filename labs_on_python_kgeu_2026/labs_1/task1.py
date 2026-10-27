import time

def sum_between_last_zeros_basic(nums):
    zeros = []
    for i in range(len(nums)):
        if nums[i] == 0:
            zeros.append(i)
    start, end = zeros[-2], zeros[-1]
    return sum(nums[start + 1 : end])

def sum_between_last_zeros_slicing(nums):
    rev = nums[::-1]
    idx1 = rev.index(0)
    idx2 = rev.index(0, idx1 + 1)
    return sum(rev[idx1 + 1 : idx2])

def sum_between_last_zeros_optimized(nums):
    current_sum = 0
    zeros_found = 0
    for i in range(len(nums) - 1, -1, -1):
        if nums[i] == 0:
            zeros_found += 1
            if zeros_found == 2:
                return current_sum
        elif zeros_found == 1:
            current_sum += nums[i]
    return 0

if __name__ == "__main__":
    N = 15_000_000
    print(f"Генерация массива из {N} элементов...")

    nums = [2] * N

    nums[-50000] = 0
    nums[-10] = 0
    
    print("Запуск тестов...\n")

    # Метод 1: В лоб
    t0 = time.perf_counter()
    res1 = sum_between_last_zeros_basic(nums)
    time1 = time.perf_counter() - t0

    # Метод 2: Срезы
    t0 = time.perf_counter()
    res2 = sum_between_last_zeros_slicing(nums)
    time2 = time.perf_counter() - t0

    # Метод 3: Оптимизированный
    t0 = time.perf_counter()
    res3 = sum_between_last_zeros_optimized(nums)
    time3 = time.perf_counter() - t0

    print(f"Метод 1 (В лоб)         | Результат: {res1} | Время: {time1:.5f} сек")
    print(f"Метод 2 (Срезы)         | Результат: {res2} | Время: {time2:.5f} сек")
    print(f"Метод 3 (Оптимизация)   | Результат: {res3} | Время: {time3:.5f} сек")