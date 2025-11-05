print('Введите строку: ', end='')
string = input()

russian_vowels = 'АаЕеЁёИиОоУуЫыЭэЮюЯя'
english_vowels = 'AaEeIiOoUu'

count = 0
for i in string:
    if russian_vowels.find(i) != -1 or english_vowels.find(i) != -1:
        count += 1

print(f'Количество гласных в строке: {count}')
