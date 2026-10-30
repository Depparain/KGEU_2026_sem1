import os

def transpose_matrix_file(src: str, dst: str):
    with open(src, "r", encoding="utf-8") as f:
        rows = [line.split() for line in f if line.strip()]

    transposed = zip(*rows)
    with open(dst, "w", encoding="utf-8") as f:
        f.writelines(" ".join(row) + "\n" for row in transposed)

if __name__ == "__main__":
    src, dst = "matrix.txt", "transposed.txt"
    with open(src, "w", encoding="utf-8") as f:
        f.write("1.0 2.0 3.0\n4.0 5.0 6.0\n7.0 8.0 9.0\n")

    transpose_matrix_file(src, dst)

    with open(dst, "r", encoding="utf-8") as f:
        print(f.read().strip())

    for p in [src, dst]:
        if os.path.exists(p):
            os.remove(p)
