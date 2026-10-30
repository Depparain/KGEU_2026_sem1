import time

def pascal_square(n):
    matrix = [[0] * n for _ in range(n)]
    for i in range(n):
        matrix[i][0] = 1
        for j in range(1, i + 1):
            matrix[i][j] = matrix[i - 1][j - 1] + matrix[i - 1][j]
    return matrix

def pascal_jagged(n):
    triangle = []
    for i in range(n):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
        triangle.append(row)
    return triangle

def pascal_1d(n):
    size = n * (n + 1) // 2
    arr = [1] * size
    for i in range(2, n):
        row_start = i * (i + 1) // 2
        prev_start = (i - 1) * i // 2
        for j in range(1, i):
            arr[row_start + j] = arr[prev_start + j - 1] + arr[prev_start + j]
    return arr

# Функция вывода для 1D массива (по условию задачи)
def print_1d_pascal(arr, n):
    print(f"--- Вывод Треугольника ({n} строк) из 1D структуры ---")
    for i in range(n):
        start = i * (i + 1) // 2
        row = arr[start : start + i + 1]
        # Центрируем вывод
        print(" ".join(map(str, row)).center(n * 3))
    print("-" * 50 + "\n")

if __name__ == "__main__":
    # Демонстрация вывода на небольшом N
    demo_arr = pascal_1d(7)
    print_1d_pascal(demo_arr, 7)

    N = 3000
    print(f"Генерация Треугольника из {N} строк ({(N * (N+1)) // 2} элементов)...")
    
    t0 = time.perf_counter()
    r1 = pascal_square(N)
    time1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    r2 = pascal_jagged(N)
    time2 = time.perf_counter() - t0

    t0 = time.perf_counter()
    r3 = pascal_1d(N)
    time3 = time.perf_counter() - t0

    print(f"Метод 1 (Квадратная матрица) | Время: {time1:.3f} сек")
    print(f"Метод 2 (Список списков)     | Время: {time2:.3f} сек")
    print(f"Метод 3 (1D Массив плоский)  | Время: {time3:.3f} сек")