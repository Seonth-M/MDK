def greet(name, greeting="Привет"):
    """Возвращает строку приветствия."""
    return f"{greeting}, {name}!"
print(greet("Аня"))
print(greet(greeting="Здравствуйте", name="Иван"))
def stats(*numbers): # произвольное число аргументов
    return min(numbers), max(numbers), sum(numbers) / len(numbers)
low, high, avg = stats(4, 8, 15, 16)

def make_user(**fields): # произвольные именованные
    return fields

print(make_user(name="Оля", role="admin"))

# Ловушка: изменяемое значение по умолчанию
def add_item(item, items=None): # не items=[]!
    if items is None:
        items = []
    items.append(item)
    return items

# lambda — короткая анонимная функция
users = [("Аня", 30), ("Боря", 22)]
users.sort(key=lambda u: u[1])

# Рекурсия
def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)
