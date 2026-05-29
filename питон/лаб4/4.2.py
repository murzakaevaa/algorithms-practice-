import numpy as np

# 1. Генерация случайной матрицы 8x8 от -10 до 10
print('1. Исходная матрица 8x8:')
matrix = np.random.randint(-10, 11, size=(8, 8))
print(matrix)
print()

# 2. Центральная часть матрицы 4x4
print('2. Центральная часть 4x4:')
center_matrix = matrix[2:6, 2:6]
print(center_matrix)
print()

# 3. Удаление строк, содержащих минимальный элемент
print('3. Матрица после удаления строк с минимальным элементом:')
min_element = np.min(matrix)
print(f"Минимальный элемент: {min_element}")

# Находим индексы строк, содержащих минимальный элемент
rows_with_min = np.any(matrix == min_element, axis=1)
print(f"Строки с минимальным элементом: {np.where(rows_with_min)[0]}")

# Удаляем эти строки
matrix_filtered = matrix[~rows_with_min]
print("Матрица после удаления:")
print(matrix_filtered)
print()

# 4. Вставка строки из минимального элемента перед первой строкой
print('4. Матрица с добавленной строкой минимальных элементов:')
min_row = np.full((1, matrix.shape[1]), min_element)
matrix_with_min_row = np.vstack([min_row, matrix])
print(matrix_with_min_row)
print()

# 5. Вычисление суммы и среднего арифметического
print('5. Сумма и среднее арифметическое:')
total_sum = np.sum(matrix)
average = np.mean(matrix)
print(f"Сумма всех элементов: {total_sum}")
print(f"Среднее арифметическое: {average:.2f}")