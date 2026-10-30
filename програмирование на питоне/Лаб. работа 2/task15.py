import os

def split_strings_by_k(src: str, out_str: str, out_char: str, k: int):
    k_idx = k - 1
    with open(src, "r", encoding="utf-8") as f_in, \
         open(out_str, "w", encoding="utf-8") as f_s, \
         open(out_char, "w", encoding="utf-8") as f_c:
        for line in f_in:
            s = line.rstrip("\r\n")
            if len(s) < k:
                f_s.write(s + "\n")
                f_c.write(" \n")
            else:
                f_s.write(s[:k] + "\n")
                f_c.write(s[k_idx] + "\n")

if __name__ == "__main__":
    src, fs, fc = "input.txt", "out_str.txt", "out_char.txt"
    with open(src, "w", encoding="utf-8") as f:
        f.write("Корот\nДлиннаяСтрока\nPython\n")

    split_strings_by_k(src, fs, fc, k=6)

    print("Строковый файл:")
    with open(fs, "r", encoding="utf-8") as f:
        print(f.read().strip())
    print("Символьный файл:")
    with open(fc, "r", encoding="utf-8") as f:
        for line in f:
            ch = line.rstrip("\r\n")
            print(f"'{ch}'" if ch == " " else ch)

    for p in [src, fs, fc]:
        if os.path.exists(p):
            os.remove(p)
