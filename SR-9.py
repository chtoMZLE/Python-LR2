print('Введите список: ', end='')
listOfNumbers = list(map(int, input().split()))

minElement = 1e9
for i in listOfNumbers:
    if i < minElement:
        minElement = i

print(f'Минимальный элемент в списке: {minElement}')
