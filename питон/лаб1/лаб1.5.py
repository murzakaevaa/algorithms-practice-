while True:
    try:
        N = int(input("Введите ширину помещения N (>=10): "))
        M = int(input("Введите высоту помещения M (>=10): "))
        if N >= 10 and M >= 10:
            break
        else:
            print("Размеры должны быть не менее 10 метров!")
    except ValueError:
        print("Пожалуйста, введите целые числа!")

while True:
    try:
        x = int(input(f"Введите начальную координату x (0-{N - 1}): "))
        y = int(input(f"Введите начальную координату y (0-{M - 1}): "))
        if 0 <= x < N and 0 <= y < M:
            break
        else:
            print(f"Координаты должны быть в диапазоне: x(0-{N - 1}), y(0-{M - 1})")
    except ValueError:
        print("Пожалуйста, введите целые числа!")

print(f"\nРобот начал движение из точки ({x}, {y})")
print("Размер помещения:", N, "x", M)
print("Команды: N - север, S - юг, W - запад, E - восток, X - закончить")


while True:
    command = input("\nВведите команду (N/S/W/E/X): ")

    if command == 'X':
        print("Программа завершена. Финальная позиция робота:", (x, y))
        break


    old_x, old_y = x, y


    if command == 'N':
        if y < M - 1:
            y += 1
    elif command == 'S':
        if y > 0:
            y -= 1
    elif command == 'E':
        if x < N - 1:
            x += 1
    elif command == 'W':
        if x > 0:
            x -= 1
    else:
        print("Неизвестная команда! Используйте: N, S, W, E, X")
        continue


    if (x, y) != (old_x, old_y):
        print(f"Робот переместился в точку ({x}, {y})")
    else:
        print("Робот уперся в стену! Позиция не изменилась:", (x, y))