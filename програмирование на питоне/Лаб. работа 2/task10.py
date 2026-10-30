import os
import re

def sum_numbers_in_file(file_path: str) -> int:
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    return sum(int(x) for x in re.findall(r"\d+", text))

if __name__ == "__main__":
    filename = "mixed.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write("a12b34c--50xyz 4")  # 12 + 34 + 50 + 4 = 100

    total = sum_numbers_in_file(filename)
    print(total)

    if os.path.exists(filename):
        os.remove(filename)
