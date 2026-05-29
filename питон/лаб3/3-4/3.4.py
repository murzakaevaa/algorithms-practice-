import zipfile
import os
from collections import Counter


def analyze_letters():
    try:
        # Создаем папку для распаковки
        extract_dir = '../voyna_i_mir_extracted'
        if not os.path.exists(extract_dir):
            os.makedirs(extract_dir)

        # Распаковываем архив
        with zipfile.ZipFile('voyna-i-mir.zip', 'r') as zf:
            zf.extractall(extract_dir)
            print("Архив успешно распакован!")

            # Показываем что распаковалось
            file_list = zf.namelist()
            print("Файлы в архиве:", file_list)

        # Ищем текстовые файлы в распакованной папке
        text_files = []
        for root, dirs, files in os.walk(extract_dir):
            for file in files:
                if file.endswith('.txt'):
                    text_files.append(os.path.join(root, file))

        if not text_files:
            print("Текстовые файлы не найдены в архиве!")
            return

        print(f"Найдены текстовые файлы: {text_files}")

        # Читаем первый текстовый файл
        text_file = text_files[0]
        print(f"Используем файл: {text_file}")

        with open(text_file, 'r', encoding='utf-8') as f:
            text = f.read()

        # Подсчет букв русского и латинского алфавита
        letters_count = Counter()
        total_letters = 0

        for char in text:
            # Проверяем, что это буква и принадлежит нужным алфавитам
            if char.isalpha():
                # Русские буквы (кириллица)
                if '\u0400' <= char <= '\u04FF':
                    letters_count[char] += 1
                    total_letters += 1
                # Латинские буквы
                elif '\u0041' <= char <= '\u005A' or '\u0061' <= char <= '\u007A':
                    letters_count[char] += 1
                    total_letters += 1

        # Сортируем по возрастанию частоты и записываем в файл
        with open('letter_statistics.txt', 'w', encoding='utf-8') as f:
            for letter, count in sorted(letters_count.items(), key=lambda x: x[1]):
                frequency = count / total_letters
                f.write(f"{letter} {frequency:.8f}\n")

        print(f"✓ Анализ завершен!")
        print(f"✓ Обработано букв: {total_letters:,}".replace(',', ' '))
        print(f"✓ Уникальных букв: {len(letters_count)}")
        print(f"✓ Результат в файле: letter_statistics.txt")

    except FileNotFoundError:
        print("✗ Ошибка: Архив 'voyna-i-mir.zip' не найден!")
        print("  Убедитесь, что файл находится в папке со скриптом")
        print(f"  Текущая папка: {os.getcwd()}")
    except Exception as e:
        print(f"✗ Произошла ошибка: {e}")


# Запускаем анализ
analyze_letters()