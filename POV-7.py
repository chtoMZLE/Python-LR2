def clean_word(text):
    punctuation = '!\"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'
    return text.strip(punctuation)


print('Введите путь до файла: ', end='')
filename = input()

file = open(filename, 'r', encoding='utf-8')

cleaned_words = []
lines = file.readlines()

for line in lines:
    words = (line.split())

    for word in words:
        cleaned = clean_word(word)

        if len(cleaned) != 0:
            cleaned_words.append(cleaned.lower())

words_frequency = {}

for word in cleaned_words:
    words_frequency[word] = words_frequency.get(word, 0) + 1

print('Частота слов в тексте:')
for word, count in words_frequency.items():
    print(f"{word} - {count}")
