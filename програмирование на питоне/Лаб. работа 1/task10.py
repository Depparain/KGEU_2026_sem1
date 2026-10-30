import time
import random
import string
import re

def count_unique_basic(text):
    words = text.split()
    unique_words = []
    for w in words:
        if w not in unique_words:
            unique_words.append(w)
    return len(unique_words)

def count_unique_set(text):
    return len(set(text.split()))

def count_unique_iter(text):
    # re.finditer ищет последовательности непробельных символов (\S+)
    return len({m.group(0) for m in re.finditer(r'\S+', text)})

if __name__ == "__main__":
    N_WORDS = 200_000
    UNIQUE_COUNT = 5_000
    
    print(f"Генерация текста из {N_WORDS} слов...")
    # Создаем пул из 5000 уникальных слов
    vocab = [''.join(random.choices(string.ascii_lowercase, k=5)) for _ in range(UNIQUE_COUNT)]
    # Генерируем длинный текст, выбирая случайные слова из пула
    text = " \n ".join(random.choice(vocab) for _ in range(N_WORDS))
    
    print("Запуск тестов...\n")

    t0 = time.perf_counter()
    r1 = count_unique_basic(text)
    time1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    r2 = count_unique_set(text)
    time2 = time.perf_counter() - t0

    t0 = time.perf_counter()
    r3 = count_unique_iter(text)
    time3 = time.perf_counter() - t0

    print(f"Метод 1 (Список)    | Найдено: {r1} | Время: {time1:.3f} сек")
    print(f"Метод 2 (Множество) | Найдено: {r2} | Время: {time2:.3f} сек")
    print(f"Метод 3 (Итератор)  | Найдено: {r3} | Время: {time3:.3f} сек")