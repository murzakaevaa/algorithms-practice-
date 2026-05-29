import pandas as pd
import matplotlib.pyplot as plt
import warnings
import numpy as np

warnings.filterwarnings('ignore')

# Настройки отображения pandas
pd.set_option('display.max_rows', 100)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', 30)

print("=" * 80)
print("1. ЗАГРУЗКА ДАТАСЕТА И ПЕРВЫЕ 100 СТРОК")
print("=" * 80)

try:
    df = pd.read_csv('Billionaires.csv', encoding='utf-8')
    print(f"Датасет успешно загружен. Размер: {df.shape[0]} строк, {df.shape[1]} столбцов")

    print("\nПервые 100 строк датасета:")
    print("-" * 100)
    print(df.head(100))
    print("-" * 100)

except FileNotFoundError:
    print("ОШИБКА: Файл 'Billionaires.csv' не найден!")
    print("Пожалуйста, поместите файл в ту же папку, что и этот скрипт.")
    exit()
except Exception as e:
    print(f"ОШИБКА при загрузке файла: {e}")
    exit()

print("\n" + "=" * 80)
print("2. АНАЛИЗ И УДАЛЕНИЕ СТОЛБЦОВ С НАИБОЛЬШИМ КОЛИЧЕСТВОМ ПРОПУСКОВ")
print("=" * 80)

# 2. Используем метод info() как в задании
print("Информация о датасете (метод info()):")
df.info()

# Определяем 4 столбца с наибольшим количеством пропусков
missing_values = df.isnull().sum()
print("\nКоличество пропусков в столбцах:")
print(missing_values.sort_values(ascending=False).head(10))

top_4_missing = missing_values.nlargest(4).index.tolist()
print(f"\n4 столбца с наибольшим количеством пропусков: {top_4_missing}")

# Удаляем эти столбцы
df_cleaned = df.drop(columns=top_4_missing)
print(f"После удаления: {df_cleaned.shape[0]} строк, {df_cleaned.shape[1]} столбцов")

print("\n" + "=" * 80)
print("3. СУММАРНЫЙ КАПИТАЛ ВСЕХ МИЛЛИАРДЕРОВ")
print("=" * 80)

# 3. Суммарный капитал - используем finalWorth как в описании
if 'finalWorth' in df_cleaned.columns:
    total_wealth = df_cleaned['finalWorth'].sum()
    print(f"Суммарный капитал всех миллиардеров: ${total_wealth:,.0f} млн")
else:
    print("ОШИБКА: Столбец 'finalWorth' не найден")
    total_wealth = 0

print("\n" + "=" * 80)
print("4. КОЛИЧЕСТВО МИЛЛИАРДЕРОВ В КАЖДОЙ СТРАНЕ")
print("=" * 80)

# 4. Количество миллиардеров в каждой стране
if 'country' in df_cleaned.columns:
    # Заполняем пропуски
    df_cleaned['country'] = df_cleaned['country'].fillna('Unknown')

    country_counts = df_cleaned['country'].value_counts()
    print(f"Всего уникальных стран: {len(country_counts)}")
    print("\nТоп-15 стран по количеству миллиардеров:")
    print(country_counts.head(15))
else:
    print("ОШИБКА: Столбец 'country' не найден")
    country_counts = pd.Series(dtype='object')

print("\n" + "=" * 80)
print("5. СТОЛБЧАТАЯ ДИАГРАММА: 10 СТРАН С НАИБОЛЬШИМ КОЛИЧЕСТВОМ МИЛЛИАРДЕРОВ")
print("=" * 80)

# 5. Столбиковая диаграмма для 10 стран
if not country_counts.empty:
    top_10_countries = country_counts.head(10)

    plt.figure(figsize=(12, 6))
    bars = plt.bar(top_10_countries.index, top_10_countries.values, color='skyblue', edgecolor='black')
    plt.title('10 стран с наибольшим количеством миллиардеров', fontsize=14, fontweight='bold')
    plt.xlabel('Страна', fontsize=12)
    plt.ylabel('Количество миллиардеров', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', alpha=0.3, linestyle='--')

    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2., height + 0.5,
                 f'{int(height)}', ha='center', va='bottom', fontweight='bold')

    plt.tight_layout()
    plt.savefig('top_10_countries.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("Диаграмма сохранена как 'top_10_countries.png'")
else:
    print("Невозможно построить диаграмму: нет данных о странах")

print("\n" + "=" * 80)
print("6. МИЛЛИАРДЕРЫ ИЗ США И КИТАЯ СТАРШЕ 70 ЛЕТ")
print("=" * 80)

# 6. Миллиардеры из США и Китая старше 70 лет
required_cols = ['lastName', 'firstName', 'age', 'country']
if all(col in df_cleaned.columns for col in required_cols):
    # Преобразуем возраст в числовой формат
    df_cleaned['age'] = pd.to_numeric(df_cleaned['age'], errors='coerce')

    # Фильтруем по условиям
    usa_china_old = df_cleaned[
        (df_cleaned['country'].isin(['United States', 'China'])) &
        (df_cleaned['age'] > 70)
        ].dropna(subset=['age'])

    if not usa_china_old.empty:
        result = usa_china_old[['lastName', 'firstName', 'age', 'country']].sort_values('age', ascending=False)
        print(f"Найдено {len(result)} миллиардеров из США и Китая старше 70 лет:")
        print("-" * 80)
        print(result.to_string(index=False))
        print("-" * 80)
    else:
        print("Не найдено миллиардеров из США или Китая старше 70 лет")
else:
    missing = [col for col in required_cols if col not in df_cleaned.columns]
    print(f"ОШИБКА: Не найдены столбцы: {missing}")

# 7. Миллиардеры из России
print("\n" + "=" * 80)
print("7. МИЛЛИАРДЕРЫ ИЗ РОССИИ И ПРОЦЕНТНОЕ РАСПРЕДЕЛЕНИЕ ИХ КАПИТАЛА")
print("=" * 80)

# Проверяем необходимые столбцы
if 'country' in df_cleaned.columns and 'finalWorth' in df_cleaned.columns:
    # Ищем российских миллиардеров
    # Приводим все названия стран к нижнему регистру для поиска
    df_cleaned['country_lower'] = df_cleaned['country'].astype(str).str.lower()

    # Создаем маску для поиска российских миллиардеров
    russia_mask = df_cleaned['country_lower'].str.contains('russia|россия|russian federation', na=False)
    russian_billionaires = df_cleaned[russia_mask].copy()

    # Удаляем временный столбец
    df_cleaned = df_cleaned.drop('country_lower', axis=1)

    if not russian_billionaires.empty:
        print(f"Найдено миллиардеров из России: {len(russian_billionaires)} человек")
        print("-" * 100)

        # Выводим список всех российских миллиардеров
        print("СПИСОК РОССИЙСКИХ МИЛЛИАРДЕРОВ:")
        print("-" * 100)

        # Создаем полное имя для вывода
        if all(col in russian_billionaires.columns for col in ['firstName', 'lastName']):
            russian_billionaires['full_name'] = russian_billionaires['firstName'] + ' ' + russian_billionaires[
                'lastName']
            display_columns = ['full_name', 'finalWorth', 'age', 'source']
        elif 'personName' in russian_billionaires.columns:
            russian_billionaires['full_name'] = russian_billionaires['personName']
            display_columns = ['full_name', 'finalWorth', 'age', 'source']
        else:
            display_columns = ['finalWorth']

        # Сортируем по капиталу (от большего к меньшему)
        russian_billionaires = russian_billionaires.sort_values('finalWorth', ascending=False)

        # Выводим таблицу
        for idx, row in russian_billionaires.iterrows():
            if 'full_name' in row:
                print(f"{row['full_name']}: ${row['finalWorth']:,.0f} млн", end="")
                if pd.notna(row.get('age')):
                    print(f", возраст: {int(row['age'])} лет", end="")
                if pd.notna(row.get('source')):
                    print(f", источник: {row['source']}", end="")
                print()
            else:
                print(f"Миллиардер: ${row['finalWorth']:,.0f} млн")

        print("-" * 100)

        # Вычисляем суммарный капитал российских миллиардеров
        russian_total_wealth = russian_billionaires['finalWorth'].sum()
        print(f"\nСУММАРНЫЙ КАПИТАЛ РОССИЙСКИХ МИЛЛИАРДЕРОВ: ${russian_total_wealth:,.0f} млн")

        # Вычисляем процентное соотношение к общему капиталу всех миллиардеров
        if total_wealth > 0:
            russian_percentage = (russian_total_wealth / total_wealth) * 100
            print(f"ДОЛЯ ОТ ОБЩЕГО КАПИТАЛА ВСЕХ МИЛЛИАРДЕРОВ: {russian_percentage:.2f}%")
        else:
            print("Невозможно вычислить процентное соотношение: общий капитал равен 0")

        # ПОСТРОЕНИЕ КРУГОВОЙ ДИАГРАММЫ
        print("\n" + "-" * 80)
        print("ПОСТРОЕНИЕ КРУГОВОЙ ДИАГРАММЫ")
        print("-" * 80)

        # Диаграмма показывает процентное соотношение капиталов российских миллиардеров
        # к суммарному капиталу ВСЕХ миллиардеров

        plt.figure(figsize=(12, 8))

        # Данные для диаграммы: капитал российских миллиардеров vs капитал остальных миллиардеров
        other_wealth = total_wealth - russian_total_wealth

        labels = ['Российские миллиардеры', 'Остальные миллиардеры']
        sizes = [russian_total_wealth, other_wealth]
        colors = ['#ff9999', '#66b3ff']
        explode = (0.1, 0)  # Выделяем сектор российских миллиардеров

        # Строим круговую диаграмму
        wedges, texts, autotexts = plt.pie(sizes, explode=explode, labels=labels, colors=colors,
                                           autopct=lambda pct: f'{pct:.1f}%\n(${pct * total_wealth / 100:,.0f} млн)',
                                           startangle=90, shadow=True,
                                           textprops={'fontsize': 12, 'fontweight': 'bold'})

        # Центральный заголовок
        plt.title('ДОЛЯ КАПИТАЛА РОССИЙСКИХ МИЛЛИАРДЕРОВ\nВ ОБЩЕМ КАПИТАЛЕ ВСЕХ МИЛЛИАРДЕРОВ',
                  fontsize=16, fontweight='bold', pad=20)

        # Легенда с дополнительной информацией
        plt.legend(wedges, [f'{labels[i]}: ${sizes[i]:,.0f} млн ({sizes[i] / total_wealth * 100:.2f}%)'
                            for i in range(len(labels))],
                   title="Детализация:",
                   loc="center left",
                   bbox_to_anchor=(1, 0, 0.5, 1),
                   fontsize=11)

        plt.axis('equal')  # Чтобы диаграмма была круглой

        plt.tight_layout()
        plt.savefig('russian_wealth_share.png', dpi=300, bbox_inches='tight')
        plt.show()

        print("✓ Круговая диаграмма сохранена как 'russian_wealth_share.png'")

    else:
        print("Миллиардеров из России не найдено в датасете.")
        print("\nУникальные страны в датасете (первые 20):")
        unique_countries = df_cleaned['country'].dropna().unique()
        print(sorted(unique_countries[:20]))
else:
    print("ОШИБКА: Не найдены необходимые столбцы 'country' и/или 'finalWorth'")

# 8. Группировка по полу и источнику богатства
print("\n" + "=" * 80)
print("8. ГРУППИРОВКА ПО ПОЛУ И ИСТОЧНИКУ БОГАТСТВА")
print("=" * 80)

# Проверяем наличие необходимых столбцов
if 'gender' in df_cleaned.columns and 'source' in df_cleaned.columns:


    # Создаем копию данных для обработки
    temp_df = df_cleaned.copy()

    # Обрабатываем пропущенные значения
    temp_df['gender'] = temp_df['gender'].fillna('Не указан')
    temp_df['source'] = temp_df['source'].fillna('Не указан')

    # Группируем данные по полу и источнику богатства
    grouped_data = temp_df.groupby(['gender', 'source']).size().reset_index(name='count')

    # Сортируем по количеству участников (по убыванию)
    grouped_data = grouped_data.sort_values('count', ascending=False)

    # Выводим статистику
    print(f"ОБЩАЯ СТАТИСТИКА:")
    print(f"• Всего уникальных комбинаций 'пол-источник богатства': {len(grouped_data)}")
    print(f"• Общее количество записей: {grouped_data['count'].sum()}")

    # Статистика по полу
    print(f"\nСТАТИСТИКА ПО ПОЛУ:")
    gender_summary = temp_df['gender'].value_counts()
    for gender, count in gender_summary.items():
        percentage = (count / len(temp_df)) * 100
        print(f"• {gender}: {count} человек ({percentage:.1f}%)")

    # Статистика по источникам богатства
    print(f"\nСТАТИСТИКА ПО ИСТОЧНИКАМ БОГАТСТВА:")
    source_summary = temp_df['source'].value_counts()
    print(f"• Всего уникальных источников: {len(source_summary)}")

    print("\nТОП-5 ИСТОЧНИКОВ БОГАТСТВА:")
    top_5_sources = source_summary.head(5)
    for source, count in top_5_sources.items():
        percentage = (count / len(temp_df)) * 100
        print(f"• {source}: {count} человек ({percentage:.1f}%)")

    # Самые частые комбинации
    print(f"\nСАМЫЕ РАСПРОСТРАНЕННЫЕ КОМБИНАЦИИ:")
    top_5_combinations = grouped_data.head(5)
    for idx, (_, row) in enumerate(top_5_combinations.iterrows(), 1):
        percentage = (row['count'] / len(temp_df)) * 100
        print(f"{idx}. Пол: {row['gender']}, Источник: {row['source']}")
        print(f"   Количество: {row['count']} человек ({percentage:.1f}%)")

    print("\n" + "-" * 80)
    print("ГРУППИРОВКА ВЫПОЛНЕНА УСПЕШНО")
    print(f"• Создано {len(grouped_data)} групп")
    print(f"• В каждой группе посчитано количество участников")
    print("-" * 80)

else:
    print("ОШИБКА: Не найдены столбцы 'gender' и/или 'source'")
print("\n" + "=" * 80)
print(" 9. Группировка по категории (отрасли)")
print("=" * 80)

# 9. Группировка по категории (отрасли)
if 'category' in df_cleaned.columns:
    # Заполняем пропуски
    df_cleaned['category'] = df_cleaned['category'].fillna('Unknown')

    # Считаем количество по категориям
    industry_counts = df_cleaned['category'].value_counts().sort_values(ascending=False)

    print("Количество миллиардеров по отраслям:")
    print("-" * 80)
    for industry, count in industry_counts.items():
        print(f"{industry}: {count}")
    print("-" * 80)
    print(f"Всего отраслей: {len(industry_counts)}")
else:
    print("ОШИБКА: Столбец 'category' не найден")

print("\n" + "=" * 80)
print("10. ГИСТОГРАММА РАСПРЕДЕЛЕНИЯ ПО ВОЗРАСТУ")
print("=" * 80)

# 10. Гистограмма распределения по возрасту (9 диапазонов)
if 'age' in df_cleaned.columns:
    # Преобразуем возраст в числовой формат и удаляем пропуски
    age_data = pd.to_numeric(df_cleaned['age'], errors='coerce').dropna()

    if not age_data.empty:
        plt.figure(figsize=(12, 6))
        n_bins = 9  # Как в задании

        counts, bins, patches = plt.hist(age_data, bins=n_bins, edgecolor='black',
                                         color='lightgreen', alpha=0.7)

        plt.title('Распределение миллиардеров по возрасту (9 диапазонов)',
                  fontsize=14, fontweight='bold')
        plt.xlabel('Возраст', fontsize=12)
        plt.ylabel('Количество миллиардеров', fontsize=12)
        plt.grid(axis='y', alpha=0.3, linestyle='--')

        # Добавляем значения над столбцами
        for i, (count, patch) in enumerate(zip(counts, patches)):
            if count > 0:
                plt.text(patch.get_x() + patch.get_width() / 2, count + 1,
                         f'{int(count)}', ha='center', va='bottom', fontweight='bold')

        # Находим диапазон с наибольшим количеством миллиардеров
        if len(counts) > 0:
            max_bin_index = counts.argmax()
            age_range_start = int(bins[max_bin_index])
            age_range_end = int(bins[max_bin_index + 1])

            # Подсвечиваем этот диапазон
            plt.axvspan(bins[max_bin_index], bins[max_bin_index + 1], alpha=0.3, color='yellow',
                        label=f'Наибольшее количество: {age_range_start}-{age_range_end} лет')

        # Средний возраст
        mean_age = age_data.mean()
        plt.axvline(mean_age, color='red', linestyle='--', linewidth=2,
                    label=f'Средний возраст: {mean_age:.1f} лет')

        plt.legend()
        plt.tight_layout()
        plt.savefig('age_distribution.png', dpi=300, bbox_inches='tight')
        plt.show()
        print("Гистограмма сохранена как 'age_distribution.png'")

        # Вывод по заданию
        print(f"\nАНАЛИЗ РЕЗУЛЬТАТОВ:")
        print(f"Больше всего миллиардеров в возрастном диапазоне {age_range_start}-{age_range_end} лет")
        print(f"В этом диапазоне {int(counts[max_bin_index])} человек")
        print(f"Средний возраст миллиардера: {mean_age:.1f} лет")

        # Дополнительная статистика
        print(f"\nДОПОЛНИТЕЛЬНАЯ СТАТИСТИКА:")
        print(f"Самый молодой миллиардер: {age_data.min():.0f} лет")
        print(f"Самый старший миллиардер: {age_data.max():.0f} лет")
        print(f"Медианный возраст: {age_data.median():.1f} лет")
        print(f"Стандартное отклонение: {age_data.std():.1f} лет")

    else:
        print("Нет данных о возрасте для построения гистограммы")
else:
    print("ОШИБКА: Столбец 'age' не найден")

print("\n" + "=" * 80)
print("ВСЕ 10 ЗАДАНИЙ ВЫПОЛНЕНЫ УСПЕШНО!")
print("=" * 80)

# Выводим общую статистику
print("\nОБЩАЯ СТАТИСТИКА:")
print(f"Всего миллиардеров в датасете: {len(df_cleaned)}")
print(f"Количество столбцов после очистки: {len(df_cleaned.columns)}")

if 'finalWorth' in df_cleaned.columns:
    print(f"\nСтатистика по капиталу:")
    print(f"  Средний капитал: ${df_cleaned['finalWorth'].mean():,.0f} млн")
    print(f"  Медианный капитал: ${df_cleaned['finalWorth'].median():,.0f} млн")
    print(f"  Максимальный капитал: ${df_cleaned['finalWorth'].max():,.0f} млн")
    print(f"  Минимальный капитал: ${df_cleaned['finalWorth'].min():,.0f} млн")

print("\n" + "=" * 80)
print("РАБОТА ЗАВЕРШЕНА")
print("=" * 80)