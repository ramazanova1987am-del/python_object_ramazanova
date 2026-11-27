n = int(input('Введите размер списка: '))
a = []

i = 0
while i < n:
    a.append(int(input('Введите элемент: ')))
    i += 1

k = int(input('Введите K: '))
l = int(input('Введите L: '))

print('Исходный список:', a)

if 1 < k < l < n:
    s = sum(a[k - 1:l])
    print('Среднее арифметическое:', s / (l - k + 1))
else:
    print('Неверные значения K и L')
