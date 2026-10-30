import os
import shutil

def copy_file(src: str, dst: str):
    shutil.copyfile(src, dst)

if __name__ == "__main__":
    src = "source.bin"
    dst = "copy_source.bin"

    with open(src, "wb") as f:
        f.write(b"Binary data test payload " * 10)

    copy_file(src, dst)
    print(f"Файл успешно скопирован в '{dst}'")

    for p in [src, dst]:
        if os.path.exists(p):
            os.remove(p)
