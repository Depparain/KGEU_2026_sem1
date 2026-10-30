import os

def extract_lower_triangular(src: str, dst: str):
    with open(src, "r", encoding="utf-8") as f_in, open(dst, "w", encoding="utf-8") as f_out:
        for i, line in enumerate(f_in):
            tokens = line.split()
            if tokens:
                f_out.write(" ".join(tokens[:i + 1]) + "\n")

if __name__ == "__main__":
    src, dst = "lower.txt", "nonzero.txt"
    with open(src, "w", encoding="utf-8") as f:
        f.write("1.5 0.0 0.0\n2.0 3.5 0.0\n4.1 5.2 6.3\n")

    extract_lower_triangular(src, dst)

    with open(dst, "r", encoding="utf-8") as f:
        print(f.read().strip())

    for p in [src, dst]:
        if os.path.exists(p):
            os.remove(p)
