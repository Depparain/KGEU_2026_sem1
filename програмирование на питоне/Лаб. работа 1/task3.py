import time

def turn_robot_basic(direction, command):
    if direction == 'С': return 'З' if command == 1 else 'В' if command == -1 else 'С'
    elif direction == 'З': return 'Ю' if command == 1 else 'С' if command == -1 else 'З'
    elif direction == 'Ю': return 'В' if command == 1 else 'З' if command == -1 else 'Ю'
    elif direction == 'В': return 'С' if command == 1 else 'Ю' if command == -1 else 'В'

TRANSITIONS = {
    ('С', 1): 'З', ('С', -1): 'В', ('С', 0): 'С',
    ('З', 1): 'Ю', ('З', -1): 'С', ('З', 0): 'З',
    ('Ю', 1): 'В', ('Ю', -1): 'З', ('Ю', 0): 'Ю',
    ('В', 1): 'С', ('В', -1): 'Ю', ('В', 0): 'В'
}
def turn_robot_dict(direction, command):
    return TRANSITIONS[(direction, command)]

COMPASS = "СЗЮВ"
def turn_robot_math(direction, command):
    return COMPASS[(COMPASS.find(direction) + command) % 4]

if __name__ == "__main__":
    N = 10_000_000
    print(f"Генерация {N} команд...")
    
    # Создаем массив из 10 миллионов запросов для стресс-теста
    queries = [('С', 1), ('З', -1), ('Ю', 0), ('В', 1)] * (N // 4)
    
    print("Запуск тестов...\n")

    t0 = time.perf_counter()
    res1 = [turn_robot_basic(d, c) for d, c in queries]
    time1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    res2 = [turn_robot_dict(d, c) for d, c in queries]
    time2 = time.perf_counter() - t0

    t0 = time.perf_counter()
    res3 = [turn_robot_math(d, c) for d, c in queries]
    time3 = time.perf_counter() - t0

    print(f"Метод 1 (if-else) | Время: {time1:.3f} сек")
    print(f"Метод 2 (Словарь) | Время: {time2:.3f} сек")
    print(f"Метод 3 (Модуль)  | Время: {time3:.3f} сек")