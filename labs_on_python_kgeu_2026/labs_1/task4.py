import time

# Метод 1: Базовый
RUS = "абвгдеёжзийклмнопрстуфхцчшщъыьэюяАБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
LAT = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
DIGITS = "0123456789"

def check_char_basic(c):
    if c in DIGITS: return "digit"
    if c in LAT: return "lat"
    if c in RUS: return "rus"
    return "unknown"

# Метод 2: Логический
def check_char_logic(c):
    if c.isdigit():
        return "digit"
    if 'a' <= c <= 'z' or 'A' <= c <= 'Z':
        return "lat"
    if 'а' <= c <= 'я' or 'А' <= c <= 'Я' or c in 'ёЁ':
        return "rus"
    return "unknown"

# Метод 3: Словарь (Хеш-таблица)
CHAR_MAP = {}
for c in DIGITS: CHAR_MAP[c] = "digit"
for c in LAT: CHAR_MAP[c] = "lat"
for c in RUS: CHAR_MAP[c] = "rus"

def check_char_dict(c):
    # Метод get позволяет избежать ошибки, если символа нет в словаре
    return CHAR_MAP.get(c, "unknown")

if __name__ == "__main__":
    N = 12_000_000
    print(f"Генерация массива из {N} символов...")
    
    # Создаем сбалансированный набор символов для тестирования
    chars = ['5', 'a', 'Ж', '9', 'Z', 'ю'] * (N // 6)
    
    print("Запуск тестов...\n")

    t0 = time.perf_counter()
    res1 = [check_char_basic(c) for c in chars]
    time1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    res2 = [check_char_logic(c) for c in chars]
    time2 = time.perf_counter() - t0

    t0 = time.perf_counter()
    res3 = [check_char_dict(c) for c in chars]
    time3 = time.perf_counter() - t0

    print(f"Метод 1 (Строки)   | Время: {time1:.3f} сек")
    print(f"Метод 2 (Диапазоны)| Время: {time2:.3f} сек")
    print(f"Метод 3 (Словарь)  | Время: {time3:.3f} сек")