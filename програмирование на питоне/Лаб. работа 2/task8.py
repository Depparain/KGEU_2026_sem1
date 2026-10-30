import os

def cross_append(file1: str, file2: str):
    with open(file1, "rb") as f1, open(file2, "rb") as f2:
        data1 = f1.read()
        data2 = f2.read()

    with open(file1, "ab") as f1:
        f1.write(data2)
    with open(file2, "ab") as f2:
        f2.write(data1)

if __name__ == "__main__":
    f1, f2 = "f1.txt", "f2.txt"
    with open(f1, "w", encoding="utf-8") as f: f.write("Первый файл.\n")
    with open(f2, "w", encoding="utf-8") as f: f.write("Второй файл.\n")

    cross_append(f1, f2)

    with open(f1, "r", encoding="utf-8") as f:
        print("Файл 1:\n" + f.read().strip())
    with open(f2, "r", encoding="utf-8") as f:
        print("Файл 2:\n" + f.read().strip())

    for p in [f1, f2]:
        if os.path.exists(p):
            os.remove(p)
