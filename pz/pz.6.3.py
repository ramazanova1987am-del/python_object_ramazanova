n = int(input('Введите размер списка: '))
a = []

i = 0
while i < n:
    a.append(int(input('Введите элемент: ')))
    i += 1

print('Исходный список:', a)

max_count = 0

for element in a:
    count = a.count(element)
    if count > max_count:
        max_count = count

print('Максимальное количество одинаковых элементов:', max_count)
