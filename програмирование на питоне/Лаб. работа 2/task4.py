import os

def append_line(file_path: str, line: str):
    with open(file_path, "a", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    filename = "test_append.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Первая строка файла\n")

    append_line(filename, "Вторая добавленная строка")

    with open(filename, "r", encoding="utf-8") as f:
        print(f.read().strip())

    if os.path.exists(filename):
        os.remove(filename)
