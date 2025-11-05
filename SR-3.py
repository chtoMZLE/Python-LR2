def fact(n):
    if n < 0:
        return 'Факториал отрицательного числа не существует'
    if n == 0 or n == 1:
        return 1
    return n * fact(n - 1)


print("Введите число: ", end='')
number = int(input())

print(f'Факториал числа {number} - это {fact(number)}.')
