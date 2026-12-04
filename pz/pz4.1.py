#Дан вественное число Х и целое число N (- 0).
#Найти значение выражения 1 - Xº/(2!) + X*/(4!) - ...+ (-1)N-X2*N/((2-N)!)
#(N! = 12 ..N). Полученное число является приближенным значением функции cos в
#точке Х.
while type( x ) != float:
    try:
        x = float( x )
    except ValueError:
        print('неправильно ввели')
        x = input('введите число X:')
n = input('введите число N:')

while type(n) != int:
    try:
        n = int(n)
    except ValueError:
        print('неправильно ввели')
        n = input('введите число N: ')
        while n <= 0:
            print('число должно быть больше нуля')

s = 1
a = 1
i = 1

while i <= n:
    a = a * (-x * x) / (( 2 * i - 1 )( 2 * i ))
    s += a
    i += 1

print('результат:', s)
