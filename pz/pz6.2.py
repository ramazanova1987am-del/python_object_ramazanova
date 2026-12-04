# 2
# Дан целочисленный список размера N. Найти максимальное количество его одинаковых элементов.
n = int(input('Введите размер списка: '))
a = []

i = 0
while i < n:
    a.append(int(input('Введите элемент: ')))
i += 1

print('Исходный список:', a)

found = False

for i in range(n):
    b = a[:i] + a[i + 1:]

    if all(b[j] >= b[j + 1] for j in range(len(b) - 1)):
        element = a[i]
        position = 0

        while position < len(b) and b[position] >= element:
            position += 1

        b.insert(position, element)
        a = b
        found = True
        break
    if found:
        print('Упорядоченный список:', a)
    else:
        print('Не удалось найти элемент, нарушающий порядок')
