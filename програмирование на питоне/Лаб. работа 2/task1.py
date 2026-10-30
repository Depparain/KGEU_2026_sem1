import os

INVALID_CHARS = set('<>:"/\\|?*')
RESERVED = {
    "CON", "PRN", "AUX", "NUL",
    "COM1", "COM2", "COM3", "COM4", "COM5", "COM6", "COM7", "COM8", "COM9",
    "LPT1", "LPT2", "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9"
}

def check_and_create_file(s: str) -> bool:
    if not s or s.endswith((" ", ".")):
        return False
    if INVALID_CHARS.intersection(s) or any(ord(c) < 32 for c in s):
        return False

    base_name = s.split(".", 1)[0].upper()
    if base_name in RESERVED:
        return False

    try:
        with open(s, "x", encoding="utf-8"):
            pass
        return True
    except OSError:
        return False

if __name__ == "__main__":
    s = "valid_file.txt"
    res = check_and_create_file(s)
    print(res)

    if res and os.path.exists(s):
        os.remove(s)
