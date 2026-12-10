#Дан список размера N и целые числа K и L (1 < K < L < N).
#Найти среднее арифметическое элементов списка с номерами от K до L включительно.
import random

n = int(input('Введите размер списка: '))
a = []
i = 0

while i < n:
    a.append(random.randint(1, 50))
    i += 1

print('Исходный список:', a)

k = int(input('Введите K: '))
l = int(input('Введите L: '))

s = 0
i = k - 1

while i < l:
    s += a[i]
    i += 1

average = s / (l - k + 1)

print('Среднее арифметическое:', average)

  
