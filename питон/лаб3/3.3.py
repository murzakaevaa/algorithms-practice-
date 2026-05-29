max_possible_number = int(input("Введите максимальное число: "))

# Создаем множество всех возможных чисел, которые мог загадать Иван
possible_numbers_set = set(range(1, max_possible_number + 1))

while True:
    sergey_guess_input = input("Нужное число есть среди вот этих чисел: ")

    if sergey_guess_input == "Помогите!":
        break

    sergey_guesses = set(map(int, sergey_guess_input.split()))

    ivan_response = input("Ответ Ивана: ")

    if ivan_response == "Да":
        possible_numbers_set &= sergey_guesses
    elif ivan_response == "Нет":
        possible_numbers_set -= sergey_guesses

    # Проверяем, не осталось ли только одно число
    # Если да, то Сергей может угадать и игра заканчивается
    if len(possible_numbers_set) == 1:
        print("Сергей угадал число!")
        break

# Выводим возможные числа, которые мог загадать Иван
sorted_possible_numbers = sorted(possible_numbers_set)
print("Иван мог загадать следующие числа:", *sorted_possible_numbers)