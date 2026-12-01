user = {"name": "Иван", "age": 25}
user["city"] = "Москва"
print(user.get("email", "не указан")) # без KeyError
for key, value in user.items():
    print(key, "→", value)

# Подсчёт слов
text = "раз два раз три раз"
counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1

from collections import Counter, defaultdict
print(Counter(text.split()).most_common(1)) # [('раз', 3)]

a, b = {1, 2, 3}, {2, 3, 4}
print(a | b, a & b, a - b) # объединение, пересечение, разность

# Генераторы коллекций (comprehensions)
squares = [x ** 2 for x in range(10) if x % 2 == 0]
lengths = {w: len(w) for w in ["кот", "собака"]}
unique_first = {w[0] for w in ["арбуз", "ананас", "банан"]}