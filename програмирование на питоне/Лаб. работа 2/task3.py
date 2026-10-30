import os
import shutil

def replace_longest_with_shortest(file1: str, file2: str, file3: str):
    files = [file1, file2, file3]
    files.sort(key=os.path.getsize)
    shortest, longest = files[0], files[-1]
    shutil.copyfile(shortest, longest)

if __name__ == "__main__":
    f1, f2, f3 = "file_a.txt", "file_b.txt", "file_c.txt"
    with open(f1, "w") as f: f.write("1" * 10)
    with open(f2, "w") as f: f.write("2" * 50)
    with open(f3, "w") as f: f.write("3" * 200)

    replace_longest_with_shortest(f1, f2, f3)
    print("Содержимое самого длинного файла успешно заменено на содержимое самого короткого.")

    for p in [f1, f2, f3]:
        if os.path.exists(p):
            os.remove(p)
