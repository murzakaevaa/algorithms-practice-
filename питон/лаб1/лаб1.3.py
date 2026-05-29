nominals = [5000, 1000, 500, 200, 100]

print("КАЛЬКУЛЯТОР ВЫДАЧИ ДЕНЕГ ИЗ БАНКОМАТА ")

try:
    amount = int(input("Введите сумму для снятия (рубли): "))


    if amount % 100 != 0:
        print(f"Невозможно выдать сумму {amount} рублей!")
        print("Сумма должна быть кратна 100 рублям.")
    elif amount <= 0:
        print("Сумма должна быть положительной!")
    else:
        banknotes = {5000: 0, 1000: 0, 500: 0, 200: 0, 100: 0}
        remaining = amount

        # Рассчитываем количество купюр каждого номинала
        for nominal in nominals:
            count = remaining // nominal  # Целочисленное деление
            banknotes[nominal] = count
            remaining -= count * nominal


        print(f"\nСумма: {amount} рублей")
        print("Количество купюр:")

        for nominal in [5000, 1000, 500, 200, 100]:
            if banknotes[nominal] > 0:
                print(f"  {nominal} руб.: {banknotes[nominal]} шт.")

except ValueError:
    print("Ошибка! Введите целое число.")