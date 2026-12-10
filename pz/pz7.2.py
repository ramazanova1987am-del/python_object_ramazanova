#Дана строка из русских слов, набранных заглавными буквами.
#Заменить последующие вхождения первой буквы каждого слова на точку.
#Количество пробелов между словами не изменять.

s = input('Введите строку: ')

result = ''
first = ''
i = 0

while i < len(s):
    if s[i] == ' ':
        result += ' '
        first = ''
    else:
        if first == '':
            first = s[i]
            result += s[i]
        elif s[i] == first:
            result += '.'
        else:
            result += s[i]
    i += 1
print('Результат:', result)

  
