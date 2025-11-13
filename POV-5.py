import random

secret_number = random.randint(1, 50)
print("Загадано число от 1 до 50")

while True:
    guess = int(input("Твоя догадка: "))

    if guess < secret_number:
        print("Слишком маленькое число! Попробуй ещё раз.")
    elif guess > secret_number:
        print("Слишком большое число! Попробуй ещё раз.")
    else:
        print(f"Поздравляю! Ты угадал число {secret_number}!")
        break
