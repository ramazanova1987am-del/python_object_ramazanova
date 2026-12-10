#Дан список размера N, все элементы которого, кроме одного,
#упорядочены по убыванию.
#Сделать список упорядоченным, переместив элемент,
#нарушающий упорядоченность, на новую позицию.
import random

n = int(input('Введите размер списка (не менее 2): '))
a = []
i = 0

while i < n - 1:
a.append(random.randint(20, 99))
i += 1

a.sort(reverse=True)

x = random.randint(0, 19)
position = random.randint(0, n - 2)
a.insert(position, x)

print('Исходный список:', a)

i = 0
while i < n:
temp = a.copy()
misplaced = temp.pop(i)
j = 0
ordered = True

while j < len(temp) - 1:
    if temp[j] < temp[j + 1]:
        ordered = False
    j += 1

if ordered:
    a = temp
    break

i += 1
position = 0

while position < len(a) and a[position] >= misplaced:
position += 1

a.insert(position, misplaced)

print('Упорядоченный список:', a)

   
