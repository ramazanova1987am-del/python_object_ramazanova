#Даны два числа. Вывести сначала большее. 
#Затем меньшее.

a = float(input('Введите первое число: '))
b = float(input('Введите второе число: '))

while type(a) != float:
    try:
        a = float(a)
    except ValueError:
        print('Неправильное число!')
        a = input('введите 1 число')

while type(b) != float:
    try:
        b = float(b)
    except ValueError:
        print('неправильное число!')
        b = input('введите 2 число')

if (a > b) :
    print (a, b)
else :
    print (b, a)

