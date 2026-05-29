import random

choices = ["камень", "ножницы", "бумага"]

print("Игра: Камень, ножницы, бумага")

while True:
    user = input("Ваш выбор (камень/ножницы/бумага): ")
    computer = random.choice(choices)

    print(f"Компьютер: {computer}")

    if user == computer:
        print("Ничья!")
    elif (user == "камень" and computer == "ножницы") or \
            (user == "ножницы" and computer == "бумага") or \
            (user == "бумага" and computer == "камень"):
        print("Вы выиграли!")
    else:
        print("Компьютер выиграл!")

    if input("Играем еще? (да/нет): ") != "да":
        break