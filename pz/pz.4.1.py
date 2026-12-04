#дано целое число N (N > 0). Найти сумму 1^1 + 2^2 + 3^3 + ... + N^N
n = int(input('введите целое число N:'))

while type(n) != int:
    try:
        n = int(n)
    except ValueError:
        print('неправильно ввели!')
        n = input('введите число N')

while n <= 0:
    print('число должно быть больше нуля!!')
    n = int(input('введите число N:'))

s = 0
i = 1

while i <= n:
    s += i ** i
    i += 1

print('сумма:', s)
