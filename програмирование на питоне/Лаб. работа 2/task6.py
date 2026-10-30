import os

def count_file_stats(file_path: str):
    words = lines = chars = 0
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            lines += 1
            chars += len(line)
            words += len(line.split())
    return words, lines, chars

if __name__ == "__main__":
    filename = "stats.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Первая строка текста\nВторая строка состоит из пяти слов\n")

    words, lines, chars = count_file_stats(filename)
    print(f"Количество слов: {words}")
    print(f"Количество строк: {lines}")
    print(f"Количество символов: {chars}")

    if os.path.exists(filename):
        os.remove(filename)
