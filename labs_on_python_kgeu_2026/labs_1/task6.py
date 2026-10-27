import time

def check_brackets_basic(s):
    stack = []
    for i in range(len(s)):
        char = s[i]
        if char in "([{": stack.append(char)
        elif char in ")]}":
            if not stack: return i + 1
            top = stack.pop()
            if (char == ')' and top != '(') or (char == ']' and top != '[') or (char == '}' and top != '{'):
                return i + 1
    return -1 if stack else 0

PAIRS = {')': '(', ']': '[', '}': '{'}
OPENING = set(PAIRS.values())
CLOSING = set(PAIRS.keys())
def check_brackets_dict(s):
    stack = []
    for i, char in enumerate(s, 1):
        if char in OPENING: stack.append(char)
        elif char in CLOSING:
            if not stack or stack.pop() != PAIRS[char]: return i
    return -1 if stack else 0

def check_brackets_optimized(s):
    stack = []
    append = stack.append
    pop = stack.pop
    matches = {')': '(', ']': '[', '}': '{'}
    for i, char in enumerate(s, 1):
        if char in "([{": append(char)
        elif char in ")]}":
            if not stack or pop() != matches[char]: return i
    return -1 if stack else 0

if __name__ == "__main__":
    N = 5_000_000
    print(f"Генерация строки из {N * 4} символов...")
    
    # Создаем гигантскую валидную строку, чтобы цикл прошел до конца
    # Пример: "(a)[b]{c}" повторяется 5 млн раз
    test_string = "(a)[b]{c}" * N 
    
    print("Запуск тестов...\n")

    t0 = time.perf_counter()
    res1 = check_brackets_basic(test_string)
    time1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    res2 = check_brackets_dict(test_string)
    time2 = time.perf_counter() - t0

    t0 = time.perf_counter()
    res3 = check_brackets_optimized(test_string)
    time3 = time.perf_counter() - t0

    print(f"Метод 1 (Индексы)    | Результат: {res1} | Время: {time1:.3f} сек")
    print(f"Метод 2 (Словарь)    | Результат: {res2} | Время: {time2:.3f} сек")
    print(f"Метод 3 (Локализация)| Результат: {res3} | Время: {time3:.3f} сек")