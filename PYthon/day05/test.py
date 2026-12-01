nums = [5, 2, 9, 1]
nums.append(7) # добавить в конец
nums.insert(0, 10) # вставить по индексу
nums.remove(2) # удалить по значению
last = nums.pop() # забрать последний
nums.sort() # сортирует на месте
print(sorted(nums, reverse=True)) # новый список
print(len(nums), sum(nums), min(nums), max(nums))

a = [1, 2, 3]
b = a # та же самая ссылка!
c = a.copy() # настоящая копия
b.append(4)
print(a, c) # [1, 2, 3, 4] [1, 2, 3]

point = (3, 4)
x, y = point # распаковка
first, *rest = [1, 2, 3, 4]
x, y = y, x # обмен значениями
for name, score in zip(["Аня", "Боря"], [90, 75]):
    print(name, score)