import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime, date
from tkinter import PhotoImage
import os


class CalendarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Календарь событий")
        self.root.geometry("500x400")

        # Создание базы данных и таблицы
        self.create_database()

        # Основное окно
        self.create_main_window()

    def create_database(self):
        """Создание базы данных и таблицы для событий"""
        self.conn = sqlite3.connect('calendar_events.db')
        self.cursor = self.conn.cursor()

        # Создание таблицы, если она не существует
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_date TEXT NOT NULL,
                event_name TEXT NOT NULL
            )
        ''')
        self.conn.commit()

    def create_main_window(self):
        """Создание главного окна приложения"""
        # Заголовок
        title_label = tk.Label(self.root, text="Календарь событий",
                               font=("Arial", 20, "bold"))
        title_label.pack(pady=20)

        # Логотип 
        try:
            # Создаем простой логотип в виде текста
            logo_label = tk.Label(self.root, text="📅", font=("Arial", 50))
            logo_label.pack(pady=10)
        except:
            logo_label = tk.Label(self.root, text="ЛОГО", font=("Arial", 30, "bold"))
            logo_label.pack(pady=10)

        # Кнопки
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=50)

        add_button = tk.Button(button_frame, text="Добавить событие",
                               font=("Arial", 12), width=20, height=2,
                               command=self.open_add_event_window)
        add_button.pack(pady=10)

        view_button = tk.Button(button_frame, text="Просмотр событий",
                                font=("Arial", 12), width=20, height=2,
                                command=self.open_view_events_window)
        view_button.pack(pady=10)

        # Кнопка выхода
        exit_button = tk.Button(self.root, text="Выход",
                                font=("Arial", 10), command=self.root.quit)
        exit_button.pack(pady=20)

    def open_add_event_window(self):
        """Открытие окна для добавления события"""
        add_window = tk.Toplevel(self.root)
        add_window.title("Добавление события")
        add_window.geometry("400x300")

        # Заголовок
        title_label = tk.Label(add_window, text="Добавить новое событие",
                               font=("Arial", 16, "bold"))
        title_label.pack(pady=20)

        # Название события
        name_frame = tk.Frame(add_window)
        name_frame.pack(pady=10)

        name_label = tk.Label(name_frame, text="Название события:", font=("Arial", 12))
        name_label.pack(side=tk.LEFT, padx=5)

        self.event_name_entry = tk.Entry(name_frame, font=("Arial", 12), width=20)
        self.event_name_entry.pack(side=tk.LEFT, padx=5)

        # Дата события
        date_frame = tk.Frame(add_window)
        date_frame.pack(pady=10)

        date_label = tk.Label(date_frame, text="Дата (ГГГГ-ММ-ДД):", font=("Arial", 12))
        date_label.pack(side=tk.LEFT, padx=5)

        self.event_date_entry = tk.Entry(date_frame, font=("Arial", 12), width=15)
        self.event_date_entry.pack(side=tk.LEFT, padx=5)
        self.event_date_entry.insert(0, date.today().strftime("%Y-%m-%d"))

        # Кнопка добавления
        add_button = tk.Button(add_window, text="Добавить",
                               font=("Arial", 12), width=15,
                               command=lambda: self.add_event_to_db(add_window))
        add_button.pack(pady=20)

        # Кнопка отмены
        cancel_button = tk.Button(add_window, text="Назад",
                                  font=("Arial", 10),
                                  command=add_window.destroy)
        cancel_button.pack(pady=10)

    def add_event_to_db(self, window):
        """Добавление события в базу данных"""
        event_name = self.event_name_entry.get().strip()
        event_date = self.event_date_entry.get().strip()

        if not event_name:
            messagebox.showerror("Ошибка", "Введите название события!")
            return

        if not event_date:
            messagebox.showerror("Ошибка", "Введите дату события!")
            return

        # Проверка формата даты
        try:
            datetime.strptime(event_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Ошибка", "Неверный формат даты! Используйте ГГГГ-ММ-ДД")
            return

        # Добавление в базу данных
        try:
            self.cursor.execute("INSERT INTO events (event_date, event_name) VALUES (?, ?)",
                                (event_date, event_name))
            self.conn.commit()
            messagebox.showinfo("Успех", "Событие успешно добавлено!")
            window.destroy()
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось добавить событие: {str(e)}")

    def open_view_events_window(self):
        """Открытие окна для просмотра событий"""
        view_window = tk.Toplevel(self.root)
        view_window.title("Просмотр событий")
        view_window.geometry("800x600")

        # a) Вывод текущей даты и дня недели (вверху окна)
        current_date_frame = tk.Frame(view_window)
        current_date_frame.pack(fill=tk.X, padx=10, pady=10)

        current_date = date.today()
        current_date_str = current_date.strftime("%d.%m.%Y")
        weekday = current_date.strftime("%A")
        weekday_translation = {
            "Monday": "Понедельник",
            "Tuesday": "Вторник",
            "Wednesday": "Среда",
            "Thursday": "Четверг",
            "Friday": "Пятница",
            "Saturday": "Суббота",
            "Sunday": "Воскресенье"
        }
        weekday_ru = weekday_translation.get(weekday, weekday)

        date_label = tk.Label(current_date_frame,
                              text=f"Текущая дата: {current_date_str}, {weekday_ru}",
                              font=("Arial", 12, "bold"))
        date_label.pack()

        main_frame = tk.Frame(view_window)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # b) Ввод года и выбор месяца (левая часть)
        left_frame = tk.Frame(main_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))

        year_frame = tk.Frame(left_frame)
        year_frame.pack(pady=10)

        year_label = tk.Label(year_frame, text="Год:", font=("Arial", 12))
        year_label.pack(side=tk.LEFT, padx=5)

        self.year_var = tk.StringVar(value=str(current_date.year))
        year_entry = tk.Entry(year_frame, textvariable=self.year_var,
                              font=("Arial", 12), width=10)
        year_entry.pack(side=tk.LEFT, padx=5)

        month_frame = tk.Frame(left_frame)
        month_frame.pack(pady=10)

        month_label = tk.Label(month_frame, text="Месяц:", font=("Arial", 12))
        month_label.pack(side=tk.LEFT, padx=5)

        months = [
            "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
            "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"
        ]

        self.month_var = tk.StringVar(value=months[current_date.month - 1])
        month_combo = ttk.Combobox(month_frame, textvariable=self.month_var,
                                   values=months, state="readonly", width=15)
        month_combo.pack(side=tk.LEFT, padx=5)

        # c) Вывод информации о событиях (правая часть)
        right_frame = tk.Frame(main_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Создаем Treeview для отображения событий
        columns = ("Дата", "День недели", "Событие", "Статус")
        self.tree = ttk.Treeview(right_frame, columns=columns, show="headings", height=15)

        # Настройка колонок
        self.tree.heading("Дата", text="Дата")
        self.tree.heading("День недели", text="День недели")
        self.tree.heading("Событие", text="Событие")
        self.tree.heading("Статус", text="Статус")

        self.tree.column("Дата", width=100)
        self.tree.column("День недели", width=120)
        self.tree.column("Событие", width=200)
        self.tree.column("Статус", width=150)

        # Добавляем scrollbar
        scrollbar = ttk.Scrollbar(right_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # d) Кнопки (внизу окна)
        button_frame = tk.Frame(view_window)
        button_frame.pack(fill=tk.X, padx=10, pady=10)

        view_button = tk.Button(button_frame, text="Просмотр",
                                font=("Arial", 12), width=15,
                                command=lambda: self.show_events(view_window))
        view_button.pack(side=tk.LEFT, padx=10)

        back_button = tk.Button(button_frame, text="Назад",
                                font=("Arial", 12), width=15,
                                command=view_window.destroy)
        back_button.pack(side=tk.RIGHT, padx=10)

        # Автоматически показываем события для текущего месяца
        self.show_events(view_window)

    def show_events(self, window):
        """Отображение событий для выбранного месяца и года"""
        # Очистка Treeview
        for item in self.tree.get_children():
            self.tree.delete(item)

        try:
            year = int(self.year_var.get())
            month_name = self.month_var.get()

            # Преобразование названия месяца в номер
            months = [
                "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
                "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"
            ]
            month = months.index(month_name) + 1

            # Получение событий из базы данных
            self.cursor.execute("SELECT event_date, event_name FROM events ORDER BY event_date")
            events = self.cursor.fetchall()

            current_date = date.today()
            events_found = False

            for event_date_str, event_name in events:
                try:
                    event_date = datetime.strptime(event_date_str, "%Y-%m-%d").date()

                    # Проверяем, соответствует ли событие выбранному году и месяцу
                    if event_date.year == year and event_date.month == month:
                        events_found = True

                        # Определяем день недели
                        weekday = event_date.strftime("%A")
                        weekday_translation = {
                            "Monday": "Понедельник",
                            "Tuesday": "Вторник",
                            "Wednesday": "Среда",
                            "Thursday": "Четверг",
                            "Friday": "Пятница",
                            "Saturday": "Суббота",
                            "Sunday": "Воскресенье"
                        }
                        weekday_ru = weekday_translation.get(weekday, weekday)

                        # Форматируем дату для отображения
                        display_date = event_date.strftime("%d.%m.%Y")

                        # Определяем статус события
                        if event_date == current_date:
                            status = "Сегодня"
                        elif event_date > current_date:
                            days_left = (event_date - current_date).days
                            status = f"Через {days_left} дн."
                        else:
                            days_passed = (current_date - event_date).days
                            status = f"{days_passed} дн. назад"

                        # Добавляем событие в Treeview
                        self.tree.insert("", tk.END, values=(display_date, weekday_ru, event_name, status))

                except ValueError:
                    continue

            if not events_found:
                self.tree.insert("", tk.END, values=("", "", "Событий не найдено", ""))

        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректный год!")

    def __del__(self):
        """Закрытие соединения с базой данных при завершении"""
        if hasattr(self, 'conn'):
            self.conn.close()


def main():
    root = tk.Tk()
    app = CalendarApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()