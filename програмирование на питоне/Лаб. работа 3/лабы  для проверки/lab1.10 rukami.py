import sys
print("Введите текст (для завершения ввода нажмите Ctrl+D или Enter на пустой строке):")
unique_words = set()
for line in sys.stdin:
    words = line.split()
    for word in words:
        unique_words.add(word)
print("Количество различных слов:", len(unique_words))