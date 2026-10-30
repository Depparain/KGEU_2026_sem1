import os

def print_directory_contents(root_path: str):
    for root, dirs, files in os.walk(root_path):
        level = root.replace(root_path, "").count(os.sep)
        indent = " " * 4 * level
        print(f"{indent}[{os.path.basename(root)}/]")
        for f in files:
            print(f"{indent}    {f}")

if __name__ == "__main__":
    folder = "demo_folder"
    os.makedirs(f"{folder}/sub1/nested", exist_ok=True)
    os.makedirs(f"{folder}/sub2", exist_ok=True)
    with open(f"{folder}/file1.txt", "w") as f: pass
    with open(f"{folder}/sub1/file2.txt", "w") as f: pass
    with open(f"{folder}/sub1/nested/file3.txt", "w") as f: pass

    print_directory_contents(folder)

    import shutil
    shutil.rmtree(folder)
