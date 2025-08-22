# --- Завдання 1 ---
print("-" * 100)
with open("data.txt", "w") as f:
    for i in range(3):
        line = input(f"Введіть рядок {i+1}: ")
        f.write(line + "\n")
print("Рядки записані у файл data.txt\n")



print("-" * 100)
try:
    with open("data.txt", "r") as f:
        lines = f.readlines()
        print("Файл data.txt існує. Вивід кожного другого рядка:")
        for i in range(1, len(lines), 2):  
            print(lines[i].strip())
except FileNotFoundError:
    print("Файл data.txt не існує.")
print()



print("-" * 100)
try:
    with open("data.txt", "r") as f:
        lines = f.readlines()
    filtered = []
    for line in lines:
        if "Python" in line:
            filtered.append(line)
    with open("filtered.txt", "w") as f:
        for line in filtered:
            f.write(line)
    print("Рядки з 'Python' записані у filtered.txt")
except FileNotFoundError:
    print("Файл data.txt не існує.")
print()



print("-" * 100)
filename = input("Введіть ім'я файлу для очищення від цифр: ")
try:
    with open(filename, "r") as f:
        content = f.read()
    cleaned = ""
    for ch in content:
        if not ch.isdigit():
            cleaned += ch
    with open("cleaned.txt", "w") as f:
        f.write(cleaned)
    print("Результат збережено у cleaned.txt")
except FileNotFoundError:
    print("Файл не знайдено.")
print()



print("-" * 100)
try:
    with open("log.txt", "r") as f:
        text = f.read().lower()

    word = ""
    words = []
    for ch in text:
        if ch.isalnum() or ch == "_":
            word += ch
        else:
            if word:
                words.append(word)
                word = ""
    if word:
        words.append(word)

    freq = {}
    for w in words:
        if w in freq:
            freq[w] += 1
        else:
            freq[w] = 1


    top10 = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:10]

    with open("word_stats.txt", "w") as f:
        for word, count in top10:
            f.write(f"{word}: {count}\n")
    print("Статистика збережена у word_stats.txt")
except FileNotFoundError:
    print("Файл log.txt не існує.")
print()


print("-" * 100)
try:
    with open("data.txt", "r") as f:
        lines = f.readlines()
    reversed_lines = []
    for i in range(len(lines)-1, -1, -1):
        reversed_lines.append(lines[i])
    with open("reversed.txt", "w") as f:
        for line in reversed_lines:
            f.write(line)
    print("Рядки у зворотному порядку збережено у reversed.txt")
except FileNotFoundError:
    print("Файл data.txt не існує.")
