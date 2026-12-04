s = input('Введи строку: ')

result = ''
i = 0

while i < len(s):
if s[i] == ' ':
result += ' '
i += 1
else:
j = i

    while j < len(s) and s[j] != ' ':
        j += 1

    word = s[i:j]
    first = word[0]
    new_word = first

    for ch in word[1:]:
        if ch == first:
            new_word += '.'
        else:
            new_word += ch

    result += new_word
    i = j
print('Результат:', result)
