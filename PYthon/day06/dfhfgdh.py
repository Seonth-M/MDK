# №1. Частотный словарь: топ-5 слов текста, без учёта регистра и знаков препинания. Сделайте сначала руками, потом через Counter .

# from collections import Counter

# text = input("Введите текст: ").lower()
# znaki = ".,!?;:-()\"'"
# for z in znaki:
#     text = text.replace(z, "")

# slova = text.split()

# # ручками ручками

# counts = {}
# for word in slova:
#     counts[word] = counts.get(word, 0) + 1

# top_manual = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:5]
# print("Топ-5 руками:")
# for word, count in top_manual:
#     print(f"{word} -> {count}")

# # 2. Через Counter
# print("Топ-5 через Counter:")
# for word, count in Counter(slova).most_common(5):
#     print(f"{word} -> {count}")

# №2. Телефонная книжка на словаре: добавить, найти, удалить, показать всех.

# kniga = {}
# while True:
#     command = input("Команда (add, find, del, show, exit): ").strip().lower()
#     if command == "add":
#         name = input("Имя: ").strip()
#         phone = input("Телефон: ").strip()
#         kniga[name] = phone
#         print("Контакт добавлен")
#     elif command == "find":
#         name = input("Кого найти: ").strip()
#         print(kniga.get(name, "Контакт не найден"))
#     elif command == "del":
#         name = input("Кого удалить: ").strip()
#         if name in kniga:
#             del kniga[name]
#             print("Контакт удален")
#         else:
#             print("Такого контакта нет")
#     elif command == "show":
#         if len(kniga) == 0:
#             print("Телефонная книжка пуста")
#         else:
#             for name, phone in kniga.items():
#                 print(f"{name} -> {phone}")
#     elif command == "exit":
#         print("Выход")
#         break
#     else:
#         print("Неизвестная команда")

# №3. Даны два списка учеников из разных кружков: кто ходит в оба, кто только в один?

# kruzhok1 = ["Аня", "Боря", "Вика", "Дима", "Егор"]
# kruzhok2 = ["Вика", "Дима", "Женя", "Катя"]

# set1 = set(kruzhok1)
# set2 = set(kruzhok2)

# oba = set1 & set2
# tolko_1 = set1 - set2
# tolko_2 = set2 - set1
# tolko_odin = tolko_1 | tolko_2

# print("Ходят в оба кружка:", oba)
# print("Только в первый:", tolko_1)
# print("Только во второй:", tolko_2)
# print("Только в один из кружков:", tolko_odin)

# №4. Из списка словарей сотрудников {"name", "dept", "salary"} получить среднюю зарплату по отделам ( defaultdict(list) ).

# from collections import defaultdict
# sotrudniki = [
#     {"name": "Аня", "dept": "IT", "salary": 100000},
#     {"name": "Боря", "dept": "IT", "salary": 120000},
#     {"name": "Вика", "dept": "HR", "salary": 70000},
#     {"name": "Дима", "dept": "HR", "salary": 80000},
#     {"name": "Егор", "dept": "Sales", "salary": 90000}
# ]
# otdely = defaultdict(list)
# for s in sotrudniki:
#     otdely[s["dept"]].append(s["salary"])
# for dept, salaries in otdely.items():
#     sred = sum(salaries) / len(salaries)
#     print(f"{dept} -> {sred:.2f}")

# №5. Перепишите три цикла из прошлых дней через генераторы списков.

spisok = ["10", "20", "30", "40"]
nums = [float(i) for i in spisok]
print("1. Числа:", nums)
nechet = [i for i in range(1, 11) if i % 2 != 0]
print("2. Нечетные:", nechet)
text = "А роза упала на лапу Азора"
glass = "аеёиоуыэюя"
glasnye = [i for i in text.lower() if i in glass]
print("3. Гласные:", glasnye)
