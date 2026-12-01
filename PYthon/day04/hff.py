# №1 Палиндром ли фраза, без учёта регистра и пробелов («А роза упала на лапу Азора»)

# G = "А роза упала на лапу Азора" 
# G = (G.lower())
# G = (G.replace(" ", ""))
# print(G == G [::-1])

# №2 Посчитать гласные и согласные во введённом тексте.

# G = "А роза упала на лапу Азора" 
# Glass = "аеёиоуыэюя"
# sogl = "бвгджзйклмнпрстфхцчшщ"

# a = 0 # Гласные
# b = 0 # Согласные

# for i in G.lower():
#     if i in Glass:
#         a += 1
#     elif i in sogl:
#         b += 1
# print(a, "Гласных")
# print(b, "Согласных")

# №3  Шифр Цезаря: сдвиг букв на N позиций, с шифрованием и расшифровкой (ord() chr() ).

# text = input("Введите текст для шифровки цезарем ")
# sdvg = int(input("Введите на сколько будт сдвиг "))
# result = ""

# for i in text:
#     n = ord(i) +sdvg
#     y = chr(n)
#     result += y
# print(result)

# №4 Из «иванов иван иванович» сделать «Иванов И. И.».

# fio = "иванов иван иванович"
# fam, name, otch = fio.split()
# fam = fam.capitalize()
# n = name[0].upper()
# o = otch[0].upper()

# result = (f"{fam} {n}. {o}.")
# print(result)

# №5 Проверка пароля: не менее 8 символов, есть цифра, заглавная и строчная буквы. Вывести, чего не хватает

# print("проверка пароля ")
# Password = input("Введите ваш пароль ")
# No_number = False
# Has_upper = False
# Has_lower = False

# if len(Password) <8:
#     print("Ваш пароль слишком короткий ")
# for i in Password:
#     if i.isdigit():
#         No_number=True
#     if i.isupper():
#         Has_upper = True
#     if i.islower():
#         Has_lower = True

# if No_number == False:
#     print("Не хватает цифры")

# if Has_upper == False:
#     print("Не хватает заглавной буквы")

# if Has_lower == False:
#     print("Не хватает строчной буквы")

# if len(Password) >=8 and No_number and Has_lower and Has_upper:
#     print("Ваш пароль надежен")
