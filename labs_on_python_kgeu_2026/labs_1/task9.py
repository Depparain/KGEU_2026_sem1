import time
import random

def mirror_basic(matrix):
    M = len(matrix)
    for i in range(M):
        for j in range(M):
            if i < j:
                temp = matrix[i][j]
                matrix[i][j] = matrix[j][i]
                matrix[j][i] = temp

def mirror_triangle(matrix):
    M = len(matrix)
    for i in range(M):
        for j in range(i + 1, M):
            temp = matrix[i][j]
            matrix[i][j] = matrix[j][i]
            matrix[j][i] = temp

def mirror_pythonic(matrix):
    M = len(matrix)
    for i in range(M):
        for j in range(i + 1, M):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

if __name__ == "__main__":
    M = 4000
    print(f"Генерация матрицы {M}x{M} ({M*M} элементов)...")
    matrix = [[random.random() for _ in range(M)] for _ in range(M)]
    
    print("Запуск тестов...\n")

    t0 = time.perf_counter()
    mirror_basic(matrix)
    time1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    mirror_triangle(matrix)
    time2 = time.perf_counter() - t0

    t0 = time.perf_counter()
    mirror_pythonic(matrix)
    time3 = time.perf_counter() - t0

    print(f"Метод 1 (Полный обход) | Время: {time1:.3f} сек")
    print(f"Метод 2 (Треугольник)  | Время: {time2:.3f} сек")
    print(f"Метод 3 (Распаковка)   | Время: {time3:.3f} сек")