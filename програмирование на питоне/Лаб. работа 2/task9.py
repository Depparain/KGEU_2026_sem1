import os

def append_line_sums(file_path: str):
    res_lines = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()
            if stripped:
                nums = [int(x) for x in stripped.split()]
                res_lines.append(f"{stripped} {sum(nums)}\n")
            else:
                res_lines.append(line)

    with open(file_path, "w", encoding="utf-8") as f:
        f.writelines(res_lines)

if __name__ == "__main__":
    filename = "sums.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write("10 20 30\n5 15\n100\n")

    append_line_sums(filename)

    with open(filename, "r", encoding="utf-8") as f:
        print(f.read().strip())

    if os.path.exists(filename):
        os.remove(filename)
