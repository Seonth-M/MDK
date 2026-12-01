# №1. Вынесите в функции проверку пароля, палиндром и шифр Цезаря из дня 4.

# def is_palindrome(text):
#     text = text.lower()
#     text = text.replace(" ", "")
#     return text == text[::-1]

# def caesar(text, sdvg, decrypt=False):
#     if decrypt:
#         sdvg = -sdvg

#     result = ""
#     for i in text:
#         n = ord(i) + sdvg
#         y = chr(n)
#         result += y
#     return result

# def check_password(password):
#     has_number = False
#     has_upper = False
#     has_lower = False

#     if len(password) < 8:
#         print("Ваш пароль слишком короткий")

#     for i in password:
#         if i.isdigit():
#             has_number = True
#         if i.isupper():
#             has_upper = True
#         if i.islower():
#             has_lower = True

#     if has_number == False:
#         print("Не хватает цифры")
#     if has_upper == False:
#         print("Не хватает заглавной буквы")
#     if has_lower == False:
#         print("Не хватает строчной буквы")

#     if len(password) >= 8 and has_number and has_lower and has_upper:
#         return True
#     else:
#         return False

# print("--- Палиндром ---")
# print(is_palindrome("А роза упала на лапу Азора"))

# print("\n--- Шифр Цезаря ---")
# shifr = caesar("Привет", 3)
# print("Зашифровано:", shifr)
# print("Расшифровано:", caesar(shifr, 3, decrypt=True))

# print("\n--- Проверка пароля ---")
# pwd = input("Введите ваш пароль: ")
# if check_password(pwd):
#     print("Ваш пароль надежен")

# №2. is_prime(n) и primes_up_to(n) , где вторая функция использует первую.

# def is_prime(n):
#     if n < 2:
#         return False
#     for j in range(2, n):
#         if n % j == 0:
#             return False
#     return True

# def primes_up_to(n):
#     primes = []
#     for i in range(2, n + 1):
#         if is_prime(i):
#             primes.append(i)
#     return primes

# b = int(input("Введите число до: "))
# print("Простые числа:", primes_up_to(b))

# №3. Рекурсивно: числа Фибоначчи и сумма элементов вложенного списка [1, [2, [3, 4]], 5] .

# def fibonacci(n):
#     if n <= 1:
#         return n
#     return fibonacci(n - 1) + fibonacci(n - 2)

# def sum_nested(items):
#     total = 0
#     for i in items:
#         if type(i) == list:
#             total += sum_nested(i)
#         else:
#             total += i
#     return total

# n = int(input("Введите номер числа Фибоначчи: "))
# print("Число Фибоначчи:", fibonacci(n))
# spisok = [1, [2, [3, 4]], 5]
# print("Сумма вложенного списка:", sum_nested(spisok))
