import time
import random

def find_saddle_basic(matrix):
    if not matrix or not matrix[0]: return 0
    M, N = len(matrix), len(matrix[0])
    
    for i in range(M):
        for j in range(N):
            val = matrix[i][j]
            if val == max(matrix[i]):
                col = [matrix[r][j] for r in range(M)]
                if val == min(col):
                    return val
    return 0

def find_saddle_cached(matrix):
    if not matrix or not matrix[0]: return 0
    
    row_maxes = [max(row) for row in matrix]
    col_mins = [min(matrix[r][c] for r in range(len(matrix))) for c in range(len(matrix[0]))]
    
    for i, row in enumerate(matrix):
        for j, val in enumerate(row):
            if val == row_maxes[i] and val == col_mins[j]:
                return val
    return 0

def find_saddle_sets(matrix):
    if not matrix or not matrix[0]: return 0
    M, N = len(matrix), len(matrix[0])
    
    max_coords = {(i, row.index(max(row))) for i, row in enumerate(matrix)}
    
    col_mins = [min(matrix[r][c] for r in range(M)) for c in range(N)]
    min_coords = set()
    for c, val in enumerate(col_mins):
        for r in range(M):
            if matrix[r][c] == val:
                min_coords.add((r, c))
                
    intersection = max_coords & min_coords
    if intersection:
        r, c = intersection.pop()
        return matrix[r][c]
    return 0

if __name__ == "__main__":
    M, N = 800, 800
    print(f"Генерация матрицы {M}x{N} ({M*N} элементов)...")
    
    # Создаем случайную матрицу
    matrix = [[random.randint(1, 10000) for _ in range(N)] for _ in range(M)]
    
    # Искусственно создаем седловую точку, чтобы алгоритмы нашли одинаковый результат
    # Максимум в своей строке (0) и минимум в своем столбце (0)
    for j in range(N): matrix[0][j] = 50  # Строка 0 состоит из 50
    for i in range(M): matrix[i][0] = 999 # Столбец 0 состоит из 999
    matrix[0][0] = 50 # Седловая точка
    
    print("Запуск тестов...\n")

    t0 = time.perf_counter()
    r1 = find_saddle_basic(matrix)
    time1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    r2 = find_saddle_cached(matrix)
    time2 = time.perf_counter() - t0

    t0 = time.perf_counter()
    r3 = find_saddle_sets(matrix)
    time3 = time.perf_counter() - t0

    print(f"Метод 1 (Тройной цикл)  | Результат: {r1} | Время: {time1:.3f} сек")
    print(f"Метод 2 (Кеширование)   | Результат: {r2} | Время: {time2:.3f} сек")
    print(f"Метод 3 (Множества)     | Результат: {r3} | Время: {time3:.3f} сек")