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
i = 0
max_count = 0
max_elem = a[i]
i += 1


while i < n:
    count = a.count(a[i])
    if count > max_count:
        max_count = count
        max_elem = a[i]
    i += 1
print(' элемент:', max_elem, 'количество:' , max_count)
