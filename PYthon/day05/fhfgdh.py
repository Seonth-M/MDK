# №1 1. Ввести числа через пробел и вывести среднее, медиану и второе по величине значение.

# text = input("введите числа через пробел ")
# spisok = text.split()
# nums = []
# no_povtore = []

# for i in spisok:
#     nums.append(float(i))

# sredznach = sum(nums) / len(nums)
# nums.sort()
# n = len(nums)
# if n % 2 !=0:
#     mediana = nums[n//2]
# else:
#     mediana = (nums[n // 2 - 1] + nums [n//2]) /2

# for i in nums:
#     if i not in no_povtore:
#         no_povtore.append(i)

# if len(no_povtore) >=2:
#     vtoroe = no_povtore[-2]
# else:
#     vtoroe = "нет тк все числа одинаковые"

# print(f"Среднее {sredznach:.2f}")
# print(f"Медиана {mediana}")
# print(f"Второе по величине: {vtoroe}")


# №2. Удалить дубликаты из списка, сохранив порядок.

# text = input("Введите элементы через пробел ")
# spisok = text.split()
# no_povtore = []

# for i in spisok:
#     if i not in no_povtore:
#         no_povtore.append(i)

# print("Список без дубликатов:", no_povtore)

# №3. Развернуть список тремя способами: срезом, методом, циклом

# spisok = input("Введите элементы через пробел ").split()
# srez = spisok[::-1]
# cikl = []
# print("1. Срезом:", srez)

# metod = spisok.copy()
# metod.reverse()
# print("2. Методом:", metod)

# for i in spisok:
#     cikl.insert(0, i)
# print("3. Циклом:", cikl)

# №4. Матрица 3×3 как список списков: вывести её транспонированной и посчитать сумму диагонали.

# matrix = []
# num = 1
# for a in range(3):
#     stroka = []
#     for b in range(3):
#         stroka.append(num)
#         num += 1
#     matrix.append(stroka)

# print("Исходная матрица:")
# for row in matrix:
#     print(row)

# transp = []
# for j in range(3):
#     stroka = []
#     for i in range(3):
#         stroka.append(matrix[i][j])
#     transp.append(stroka)

# print("Транспонированная матрица:")
# for row in transp:
#     print(row)

# summa = 0
# for i in range(3):
#     summa += matrix[i][i]

# print("Сумма диагонали:", summa)

# №5. Консольный список покупок: команды add , del , show , exit .

# pokupki = []

# while True:
#     command = input("Введите команду (add, del, show, exit): ").strip().lower()
#     if command == "add":
#         item = input("Что добавить: ").strip()
#         pokupki.append(item)
#         print("Добавлено")
#     elif command == "del":
#         item = input("Что удалить: ").strip()
#         if item in pokupki:
#             pokupki.remove(item)
#             print("Удалено")
#         else:
#             print("Такого товара нет")
#     elif command == "show":
#         if len(pokupki) == 0:
#             print("Список пуст")
#         else:
#             for i, tovar in enumerate(pokupki, 1):
#                 print(f"{i}. {tovar}")
#     elif command == "exit":
#         print("Выход")
#         break
#     else:
#         print("Неизвестная команда")

