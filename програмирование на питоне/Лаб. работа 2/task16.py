import os

def extract_days_and_months(src: str, days_file: str, months_file: str):
    with open(src, "r", encoding="utf-8") as f_in, \
         open(days_file, "w", encoding="utf-8") as f_d, \
         open(months_file, "w", encoding="utf-8") as f_m:
        for line in f_in:
            line = line.strip()
            if len(line) >= 10:
                f_d.write(f"{int(line[0:2])}\n")
                f_m.write(f"{int(line[3:5])}\n")

if __name__ == "__main__":
    src, fd, fm = "dates.txt", "days.txt", "months.txt"
    with open(src, "w", encoding="utf-8") as f:
        f.write("16/04/2001\n01/09/2026\n31/12/1999\n")

    extract_days_and_months(src, fd, fm)

    print("Файл дней:")
    with open(fd, "r", encoding="utf-8") as f: print(f.read().strip())
    print("Файл месяцев:")
    with open(fm, "r", encoding="utf-8") as f: print(f.read().strip())

    for p in [src, fd, fm]:
        if os.path.exists(p):
            os.remove(p)
