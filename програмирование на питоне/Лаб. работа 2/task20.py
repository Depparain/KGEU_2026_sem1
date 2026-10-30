import os

def get_upper_triangular_element(file_path: str, i: int, j: int) -> tuple[int, float]:
    with open(file_path, "r", encoding="utf-8") as f:
        rows = [line.split() for line in f if line.strip()]

    n = len(rows)
    if i < 1 or i > n or j < 1 or j > n:
        return n, -1.0
    if i > j:
        return n, 0.0

    offset = j - i
    return n, float(rows[i - 1][offset])

if __name__ == "__main__":
    matrix_file = "upper.txt"
    with open(matrix_file, "w", encoding="utf-8") as f:
        f.write("1.1 2.2 3.3\n4.4 5.5\n6.6\n")

    i, j = 1, 2
    order, val = get_upper_triangular_element(matrix_file, i, j)
    print(f"Порядок матрицы: {order}")
    print(f"Элемент: {val}")

    if os.path.exists(matrix_file):
        os.remove(matrix_file)
