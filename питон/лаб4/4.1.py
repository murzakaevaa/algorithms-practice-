def kollats(x):

    current = x

    while current != 1:
        yield current

        if current % 2 == 1:  # если число нечётное
            current = 3 * current + 1
        else:  # если число чётное
            current = current // 2

    yield 1  # добавляем конечную единицу


# Примеры использования:
print("Последовательность для числа 3:")
for num in kollats(3):
    print(num)

print("Последовательность для числа 6:")
for num in kollats(6):
    print(num)

print("\nПоследовательность для числа 11:")
for num in kollats(11):
    print(num)

print("\nПоследовательность для числа 27:")
collatz_27 = list(kollats(27))
print(collatz_27)