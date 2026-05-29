def main():
    # Открываем файлы для чтения
    with open('russian.txt', 'r', encoding='utf-8') as file_ru, \
            open('english.txt', 'r', encoding='utf-8') as file_en:

        # Читаем все строки из файлов
        russian_words = [line.strip() for line in file_ru if line.strip()]
        english_words = [line.strip() for line in file_en if line.strip()]

    # Проверяем, что количество слов совпадает
    if len(russian_words) != len(english_words):
        print("Ошибка: количество слов в файлах не совпадает")
        return

    correct_count = 0
    total_count = len(russian_words)

    # Проходим по всем словам
    for i in range(total_count):
        russian_word = russian_words[i]
        correct_translation = english_words[i]

        # Выводим русское слово и ждем перевод
        print(f"Слово: {russian_word}")
        user_translation = input("Перевод: ").strip()

        # Сравниваем с правильным переводом
        if user_translation.lower() == correct_translation.lower():
            print("Верно")
            correct_count += 1
        else:
            print("Неверно")
        print()

    # Вычисляем и выводим оценку
    percentage = (correct_count / total_count) * 100

    if percentage >= 90:
        grade = 5
    elif percentage >= 75:
        grade = 4
    elif percentage >= 60:
        grade = 3
    elif percentage >= 40:
        grade = 2
    else:
        grade = 1

    print(f"Правильных ответов: {correct_count} из {total_count}")
    print(f"Оценка: {grade}")


if __name__ == "__main__":
    main()