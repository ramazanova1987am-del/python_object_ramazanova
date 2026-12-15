# Дан список размера N, все элементы которого,
# кроме одного, упорядочены по убыванию.
# Сделать список упорядоченным, переместив элемент,
# нарушающий упорядоченность, на новую позицию.

import random

n = int(input('Введите размер списка: '))

if n >= 3:

    a = random.sample(range(1, n * 10 + 1), n)

    a.sort(reverse=True)

    old_index = random.randrange(n)

    element = a.pop(old_index)

    new_index = random.randrange(n)

    while new_index == old_index:
        new_index = random.randrange(n)

    a.insert(new_index, element)

    print('Исходный список:', a)

    bad_index = -1
    i = 0

    while i < n:
        temp = a[:i] + a[i + 1:]

        ordered = True
        j = 0

        while j < len(temp) - 1:
            if temp[j] < temp[j + 1]:
                ordered = False
                break
            j += 1

        if ordered:
            bad_index = i
            break

        i += 1

    # Удаляем элемент, нарушающий порядок
    element = a.pop(bad_index)

    i = 0

    while i < len(a) and a[i] > element:
        i += 1

    # Вставляем элемент на правильное место
    a.insert(i, element)

    print('Упорядоченный список:', a)

else:
    print('Ошибка! Размер списка должен быть не меньше 3.')
