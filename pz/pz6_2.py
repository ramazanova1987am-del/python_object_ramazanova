#Дан целочисленный список размера N.
#Найти максимальное количество его одинаковых элементов.

import random

n = int(input('Введите размер списка: '))
a = []
i = 0

while i < n:
    a.append(random.randint(1, 10))
    i += 1

print('Исходный список:', a)

max_count = 0
i = 0

while i < n:
    count = 0
    j = 0
while j < n:
    if a[i] == a[j]:
        count += 1
    j += 1

if count > max_count:
    max_count = count

    i += 1
print('Максимальное количество одинаковых элементов:', max_count)
