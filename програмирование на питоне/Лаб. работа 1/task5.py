import time
import re

def check_number_try(s):
    try:
        int(s)
        return 1
    except ValueError:
        try:
            float(s)
            return 2
        except ValueError:
            return 0

def check_number_str(s):
    if s.startswith('-'): s = s[1:]
    if not s: return 0
    if s.isdigit(): return 1
    if s.count('.') == 1 and s.replace('.', '', 1).isdigit(): return 2
    return 0

INT_RE = re.compile(r'^-?\d+$')
FLOAT_RE = re.compile(r'^-?\d*\.\d+$|^-?\d+\.\d*$')
def check_number_regex(s):
    if INT_RE.match(s): return 1
    if FLOAT_RE.match(s): return 2
    return 0

if __name__ == "__main__":
    N = 12_000_000
    print(f"Генерация массива из {N} строк...")
    
    # Создаем смешанный массив: 33% целых, 33% вещественных, 33% текста
    strings = ['12345', '-45.67', 'not_a_number', '0', '3.14159', '12abc'] * (N // 6)
    
    print("Запуск тестов...\n")

    t0 = time.perf_counter()
    res1 = [check_number_try(s) for s in strings]
    time1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    res2 = [check_number_str(s) for s in strings]
    time2 = time.perf_counter() - t0

    t0 = time.perf_counter()
    res3 = [check_number_regex(s) for s in strings]
    time3 = time.perf_counter() - t0

    print(f"Метод 1 (try-except)| Время: {time1:.3f} сек")
    print(f"Метод 2 (str methods)| Время: {time2:.3f} сек")
    print(f"Метод 3 (Regex)     | Время: {time3:.3f} сек")