# Фунция находит количество квадратов

def count_squares(a, b):
    t = 0

    while a != b:
        if a > b:
            a -= b
        else:
            b -= a
        t += 1
    return t + 1

A = input('Введи первую сторону прямоугольника: ')

while type(A) != int:
    try:
        A = int(A)
        if A <= 0:
            raise ValueError
    except ValueError:
            print('Неправильно ввели!')
            A = input('Введи натуральное число: ')

B = input('Введи вторую сторону прямоугольника: ')

while type(B) != int:
    try:
        A = int(A)
        if A <= 0:
            raise ValueError
    except ValueError:
        print('Неправильно ввели!')
        B = input('Введи натуральное число: ')

    print('Количество квадратов:', count_squares(A, B))
