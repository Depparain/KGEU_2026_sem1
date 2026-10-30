import os

def read_square_matrix(path: str) -> list[list[float]] | None:
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return None
    matrix = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                try:
                    matrix.append([float(x) for x in line.split()])
                except ValueError:
                    return None
    n = len(matrix)
    if n == 0 or any(len(row) != n for row in matrix):
        return None
    return matrix

def multiply_matrices_files(sa: str, sb: str, sc: str):
    a = read_square_matrix(sa)
    b = read_square_matrix(sb)

    if a is None or b is None or len(a) != len(b):
        with open(sc, "w", encoding="utf-8"):
            pass
        return

    b_t = list(zip(*b))
    with open(sc, "w", encoding="utf-8") as f:
        for row_a in a:
            row_c = [f"{sum(x * y for x, y in zip(row_a, col_b)):.2f}" for col_b in b_t]
            f.write(" ".join(row_c) + "\n")

if __name__ == "__main__":
    fa, fb, fc = "matA.txt", "matB.txt", "matC.txt"
    with open(fa, "w", encoding="utf-8") as f: f.write("1 2\n3 4\n")
    with open(fb, "w", encoding="utf-8") as f: f.write("2 0\n1 2\n")

    multiply_matrices_files(fa, fb, fc)

    with open(fc, "r", encoding="utf-8") as f:
        print(f.read().strip())

    for p in [fa, fb, fc]:
        if os.path.exists(p):
            os.remove(p)
