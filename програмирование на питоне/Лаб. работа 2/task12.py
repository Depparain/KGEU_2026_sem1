import os

def count_existing_files(names: list[str], directory: str = ".") -> int:
    return sum(1 for name in names if os.path.isfile(os.path.join(directory, name)))

if __name__ == "__main__":
    test_files = ["file1.txt", "file2.txt", "file3.txt", "file4.txt"]
    with open("file1.txt", "w") as f: pass
    with open("file3.txt", "w") as f: pass

    count = count_existing_files(test_files)
    print(count)

    for f in ["file1.txt", "file3.txt"]:
        if os.path.exists(f):
            os.remove(f)
