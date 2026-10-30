import os

def duplicate_reverse(file_path: str):
    with open(file_path, "r", encoding="utf-8") as f:
        nums = f.read().split()

    with open(file_path, "a", encoding="utf-8") as f:
        f.write(" " + " ".join(reversed(nums)))

if __name__ == "__main__":
    filename = "nums.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write("1 2 3 4 5")

    duplicate_reverse(filename)

    with open(filename, "r", encoding="utf-8") as f:
        print(f.read().strip())

    if os.path.exists(filename):
        os.remove(filename)
