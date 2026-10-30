import os
import re

def extract_emails(file_path: str) -> list[str]:
    pattern = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
    with open(file_path, "r", encoding="utf-8") as f:
        return pattern.findall(f.read())

if __name__ == "__main__":
    filename = "contacts.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Почты: student@kgeu.ru, support@service.com, неправильная: @test.ru\n")

    emails = extract_emails(filename)
    print(emails)

    if os.path.exists(filename):
        os.remove(filename)
