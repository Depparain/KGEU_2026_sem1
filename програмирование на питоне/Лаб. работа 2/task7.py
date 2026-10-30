import os
import re

def find_lines_with_word(file_path: str, word: str) -> list[str]:
    pattern = re.compile(rf"(?iu)\b{re.escape(word)}\b")
    matches = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            if pattern.search(line):
                matches.append(line.rstrip())
    return matches

if __name__ == "__main__":
    filename = "search.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Кот спит на диване.\nБойкот объявлен всем.\nЧерный кот перебежал дорогу.\n")

    for line in find_lines_with_word(filename, "кот"):
        print(line)

    if os.path.exists(filename):
        os.remove(filename)
