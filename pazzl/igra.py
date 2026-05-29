import random
import tkinter as tk

from PIL import Image, ImageDraw, ImageFont, ImageTk


# FIX_ME: Не хватало двух пустых строк перед классом
# /// <summary>
# /// Класс игры Пазлы. Управляет всем игровым процессом и интерфейсом.
# /// </summary>
class PuzzleGame:
    """Класс игры Пазлы. Управляет всем игровым процессом и интерфейсом."""

    def __init__(self, root):
        # /// <summary>
        # /// Инициализирует игру, настраивает главное окно и создает элементы интерфейса.
        # /// </summary>
        # /// <param name="root">
        # /// Главное окно приложения Tkinter (объект tk.Tk).
        # /// </param>
        # /// <remarks>
        # /// Запускает и настраивает базовое состояние игры.
        # /// </remarks>

        # FIX_ME: Имя переменных в snake_case
        # self.root = root
        self._root = root
        self._root.title("Пазлы")

        # FIX_ME: Имя переменных в snake_case
        # self.root = root
        self._root = root
        self._root.title("Пазлы")

        # Настройки окна
        self._root.geometry("800x600")
        self._root.minsize(700, 500)
        self._root.resizable(True, True)

        # FIX_ME:  Имя переменных в snake_case
        # self.board_size = 3
        self._board_size = 3

        # FIX_ME: Длина строки
        # self._tiles = [i for i in range(1, self._board_size * self._board_size + 1)]
        self._tiles = [
            i for i in range(1, self._board_size * self._board_size + 1)
        ]

        # FIX_ME: Имя переменных в snake_case
        #  self.target_position = [0] * ...
        self._target_position = [0] * (self._board_size * self._board_size)

        # FIX_ME: Имя метода в snake_case
        # self.create_interface()
        self._create_interface()

        # FIX_ME: Имя метода в snake_case
        # self.load_image()
        self._load_image()

        # FIX_ME: Имя метода в snake_case
        # self.shuffle_tiles()
        self._shuffle_tiles()

        # FIX_ME: Имя метода в snake_case
        # self.draw_tiles()
        self._draw_tiles()

        # FIX_ME: Имя метода в snake_case
        #self.bind_events()
        self._bind_events()

    # FIX_ME: Имя метода в snake_case
    # def create_interface(self):
    def _create_interface(self):
        # /// <summary>
        # /// Создает все графические элементы игры: окна для картинок, надписи и списки путей.
        # /// </summary>
        # /// <remarks>
        # /// Создает и визуально размещает игровые поля и надписи на главном окне.
        # /// </remarks>

        # FIX_ME: Имя переменных в snake_case
        # self.game_frame = tk.Frame(...)
        self._game_frame = tk.Frame(self._root, bg="#D6E5CC")

        # FIX_ME: Длина строки больше 79 символов
        # self._game_frame.grid(row=0, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)
        self._game_frame.grid(
            row=0, column=0, columnspan=2, sticky="nsew", padx=10, pady=10
        )

        # FIX_ME: Имя переменных в snake_case
        # self.canvas_width = 300
        self._canvas_width = 300

        # FIX_ME: Имя переменных в snake_case
        # self.canvas_height = 300
        self._canvas_height = 300

        # FIX_ME:Имя переменных в snake_case
        # self.canvas1 = tk.Canvas(...)
        # FIX_ME: Длина строки больше 79 символов
        self._canvas1 = tk.Canvas(
            self._game_frame, width=self._canvas_width,
            height=self._canvas_height, bg="#D6E5CC",
            highlightthickness=2, highlightbackground="#354828"
        )
        self._canvas1.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        # FIX_ME: Имя переменных в snake_case
        # self.canvas2 = tk.Canvas(...)
        self._canvas2 = tk.Canvas(
            self._game_frame, width=self._canvas_width,
            height=self._canvas_height, bg="#D6E5CC",
            highlightthickness=2, highlightbackground="#354828"
        )
        self._canvas2.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

        # FIX_ME: Имя переменных в snake_case
        # self.label1 = tk.Label(...)
        tk.Label(
            self._game_frame, text="Перемешанные фрагменты",
            bg="#D6E5CC", fg="#354828", font=("Arial", 12, "bold")
        ).grid(row=1, column=0, pady=(0, 10))

        # FIX_ME: Имя переменных в snake_case
        # self.label2 = tk.Label(...)
        tk.Label(
            self._game_frame, text="Поле для сборки",
            bg="#D6E5CC", fg="#354828", font=("Arial", 12, "bold")
        ).grid(row=1, column=1, pady=(0, 10))

        # FIX_ME: Имя переменных в snake_case
        # self.image_paths = [...]
        self._image_paths = [
            'puzzle_image.jpg',
            'puzzle_image1.jpg',
            'puzzle_image2.jpg',
            'puzzle_image3.jpg',
            'puzzle_image4.jpg',
            'puzzle_image5.jpg',
            'puzzle_image6.jpg',
            'puzzle_image7.jpg',
        ]

        # FIX_ME: Имя переменных в snake_case
        # self.current_image_index = 0
        self._current_image_index = 0

        # Панель управления
        self._create_control_panel()

    def _create_control_panel(self):
        # /// <summary>
        # /// Создает нижнюю панель с кнопками "Сменить изображение" и "Новая игра".
        # /// </summary>
        # /// <remarks>
        # /// Добавляет интерактивные кнопки управления в нижнюю часть окна.
        # /// </remarks>

        # FIX_ME: Имя переменных в snake_case
        # self.control_frame = tk.Frame(...)
        self._control_frame = tk.Frame(self._root, bg="#D6E5CC")
        self._control_frame.grid(row=1, column=0, columnspan=2, pady=10)

        # FIX_ME: Имя переменных в snake_case
        # self.change_image_button = tk.Button(...)
        tk.Button(
            self._control_frame, text="Сменить изображение",
            command=self._change_image, bg="#354828", fg="white",
            font=("Arial", 10, "bold"), padx=20, pady=5
        ).pack(side=tk.LEFT, padx=5)

        # FIX_ME: Имя переменных в snake_case
        # self.restart_button = tk.Button(...)
        tk.Button(
            self._control_frame, text="Новая игра",
            command=self._reset_game, bg="#354828", fg="white",
            font=("Arial", 10, "bold"), padx=20, pady=5
        ).pack(side=tk.LEFT, padx=5)

    def _bind_events(self):
        # /// <summary>
        # /// Связывает действия пользователя (клики мышкой, изменение размера окна) с функциями программы.
        # /// </summary>
        # /// <remarks>
        # /// Программа начинает реагировать на щелчки мыши по полям и на растягивание окна.
        # /// </remarks>

        # FIX_ME: Имена методов в snake_case
        # self.canvas1.bind("<Button-1>", self.tile_click)
        self._canvas1.bind("<Button-1>", self._on_tile_click)
        self._canvas2.bind("<Button-1>", self._on_target_click)
        self._root.bind("<Configure>", self._on_window_resize)

    def _on_window_resize(self, event):
        # /// <summary>
        # /// Автоматически подстраивает размеры игровых полей, когда пользователь меняет размер окна.
        # /// </summary>
        # /// <param name="event">
        # /// Объект события Tkinter, содержащий информацию о новых размерах окна.
        # /// </param>
        # /// <remarks>
        # /// Пересчитывает размеры картинок под новое окно и плавно обновляет их интерфейс.
        # /// </remarks>

        if event.widget == self._root:
            window_width = self._root.winfo_width()
            window_height = self._root.winfo_height()
            available_width = window_width - 100
            available_height = window_height - 150
            new_size = min(available_width // 2, available_height)
            new_size = max(200, min(new_size, 400))

            if new_size != self._canvas_width:
                self._canvas_width = new_size
                self._canvas_height = new_size
                self._canvas1.config(
                    width=self._canvas_width, height=self._canvas_height
                )
                self._canvas2.config(
                    width=self._canvas_width, height=self._canvas_height
                )
                self._load_image()
                self._draw_tiles()

    def _load_image(self):
        # /// <summary>
        # /// Загружает картинку из файла и разрезает её на равные квадратные кусочки (пазлы).
        # /// </summary>
        # /// <remarks>
        # /// Нарезает картинку на фрагменты и сохраняет их в памяти. Если картинка не найдена — создает цветные заглушки.
        # /// </remarks>
        try:
            image = Image.open(self._image_paths[self._current_image_index])

            # FIX_ME: Имя переменных в snake_case
            # self.puzzle_image = image.resize(...)
            self._puzzle_image = image.resize(
                (self._canvas_width, self._canvas_height)
            )

            # FIX_ME: Имя переменных в snake_case
            # self.image_tiles = []
            self._image_tiles = []

            tile_width = self._puzzle_image.width // self._board_size
            tile_height = self._puzzle_image.height // self._board_size

            for i in range(self._board_size):
                for j in range(self._board_size):
                    # FIX_ME: Длина строки
                    box = (
                        j * tile_width,
                        i * tile_height,
                        (j + 1) * tile_width,
                        (i + 1) * tile_height
                    )
                    tile_image = self._puzzle_image.crop(box)
                    tile_size = self._canvas_width // self._board_size
                    tile_image = tile_image.resize(
                        (tile_size, tile_size), Image.Resampling.LANCZOS
                    )
                    self._image_tiles.append(ImageTk.PhotoImage(tile_image))
        except Exception as e:
            # FIX_ME: Длина строки
            print(f"Ошибка загрузки изображения: {e}")
            self._create_placeholder_images()

    def _create_placeholder_images(self):
        # /// <summary>
        # /// Создает разноцветные квадраты с номерами, если реальная картинка не смогла загрузиться.
        # /// </summary>
        # /// <remarks>
        # /// Заполняет игру временными цветными карточками с цифрами вместо фото.
        # /// </remarks>

        self._image_tiles = []
        tile_size = self._canvas_width // self._board_size

        colors = [
            '#FF6B6B', '#4ECDC4', '#FFD166', '#06D6A0', '#118AB2',
            '#EF476F', '#073B4C', '#7209B7', '#F72585', '#3A86FF'
        ]

        for i in range(self._board_size * self._board_size):
            img = Image.new(
                'RGB', (tile_size, tile_size), colors[i % len(colors)]
            )
            draw = ImageDraw.Draw(img)

            try:
                font = ImageFont.truetype("arial.ttf", 36)
            except IOError:
                font = ImageFont.load_default()

            text = str(i + 1)
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            position = ((tile_size - text_width) // 2,
                        (tile_size - text_height) // 2)
            draw.text(position, text, font=font, fill="white")
            self._image_tiles.append(ImageTk.PhotoImage(img))

    def _change_image(self):
        # /// <summary>
        # /// Переключает игру на следующую картинку по кругу из списка доступных.
        # /// </summary>
        # /// <remarks>
        # /// Меняет обои игры, перемешивает новые кусочки и полностью перерисовывает экран.
        # /// </remarks>
        self._current_image_index = (
                                            self._current_image_index + 1
                                    ) % len(self._image_paths)
        self._load_image()
        self._shuffle_tiles()
        self._draw_tiles()

    def _shuffle_tiles(self):
        # /// <summary>
        # /// Случайным образом перемешивает кусочки пазла в левом поле перед началом игры.
        # /// </summary>
        # /// <remarks>
        # /// Перетасовывает порядок элементов в левом пуле (в памяти программы).
        # /// </remarks>

        random.shuffle(self._tiles)

    def _draw_tiles(self):
        # /// <summary>
        # /// Очищает оба игровых поля и заново рисует на них все кусочки пазлов в актуальном положении.
        # /// </summary>
        # /// <remarks>
        # /// Выводит на экран обновленное и актуальное расположение всех картинок-пазлов.
        # /// </remarks>

        self._canvas1.delete("all")
        self._canvas2.delete("all")
        tile_size = self._canvas_width // self._board_size

        # Отрисовка левого поля
        for index, tile in enumerate(self._tiles):
            x = (index % self._board_size) * tile_size
            y = (index // self._board_size) * tile_size

            # FIX_ME: Сравнение с 0 заменить на if tile:
            # if tile != 0:
            if tile:
                self._canvas1.create_image(
                    x, y, anchor=tk.NW, image=self._image_tiles[tile - 1]
                )
            else:
                self._canvas1.create_rectangle(
                    x, y, x + tile_size, y + tile_size, fill="white",
                    outline="#354828"
                )
            self._canvas1.create_rectangle(
                x, y, x + tile_size, y + tile_size, outline="#354828",
                width=1
            )

        # Отрисовка правого поля
        for index, tile in enumerate(self._target_position):
            x = (index % self._board_size) * tile_size
            y = (index // self._board_size) * tile_size

            # FIX_ME: Сравнение с 0 заменить на if tile:
            # if tile != 0:
            if tile:
                self._canvas2.create_image(
                    x, y, anchor=tk.NW, image=self._image_tiles[tile - 1]
                )
            else:
                self._canvas2.create_rectangle(
                    x, y, x + tile_size, y + tile_size, fill="white",
                    outline="#354828"
                )
            self._canvas2.create_rectangle(
                x, y, x + tile_size, y + tile_size, outline="#354828",
                width=1
            )

    def _on_tile_click(self, event):
        # /// <summary>
        # /// Определяет, по какому именно кусочку кликнули на левом поле, и запускает его перемещение.
        # /// </summary>
        # /// <param name="event">
        # /// Объект события клика, хранящий точные координаты мыши (x и y) в пикселях.
        # /// </param>
        # /// <remarks>
        # /// Вычисляет, на какой именно кубик нажал игрок, и дает команду переместить его вправо.
        # /// </remarks>

        tile_size = self._canvas_width // self._board_size
        x, y = event.x // tile_size, event.y // tile_size
        tile_num = y * self._board_size + x

        if tile_num < len(self._tiles):
            self._move_tile_to_target(tile_num)

    def _on_target_click(self, event):
        # /// <summary>
        # /// Определяет, по какой ячейке кликнули на правом поле (поле сборки), и запускает возврат кусочка обратно.
        # /// </summary>
        # /// <param name="event">
        # /// Объект события клика, хранящий точные координаты мыши (x и y) в пикселях.
        # /// </param>
        # /// <remarks>
        # /// Вычисляет, на какой собранный кубик нажал игрок, и дает команду вернуть его обратно в левый пул.
        # /// </remarks>

        tile_size = self._canvas_width // self._board_size
        x, y = event.x // tile_size, event.y // tile_size
        target_num = y * self._board_size + x

        if target_num < len(self._target_position):
            self._move_tile_from_target(target_num)

    def _move_tile_to_target(self, tile_num):
        # /// <summary>
        # /// Переносит кусочек пазла из левого поля на первое свободное место в правом поле.
        # /// </summary>
        # /// <param name="tile_num">
        # /// Целое число — порядковый номер ячейки в левом поле, откуда забирают пазл.
        # /// </param>
        # /// <remarks>
        # /// Перемещает фрагмент в списке позиций и обновляет графику на экране.
        # /// </remarks>

        # FIX_ME: Сравнение с 0 заменить на if not:
        # if self.tiles[tile_num] == 0:
        if not self._tiles[tile_num]:
            return

        for index in range(len(self._target_position)):
            # FIX_ME: Сравнение с 0 заменить на if not:
            # if self.target_position[index] == 0:
            if not self._target_position[index]:
                self._target_position[index] = self._tiles[tile_num]
                self._tiles[tile_num] = 0
                break

        self._draw_tiles()
        self._check_game_status()

    def _move_tile_from_target(self, target_num):
        # /// <summary>
        # /// Убирает кусочек пазла из правого поля сборки и возвращает его на первое свободное место в левое поле.
        # /// </summary>
        # /// <param name="target_num">
        # /// Целое число — порядковый номер ячейки в правом поле, откуда забирают пазл.
        # /// </param>
        # /// <remarks>
        # /// Возвращает фрагмент в исходный пул и обновляет картинку на экране.
        # /// </remarks>

        # FIX_ME: Сравнение с 0 заменить на if not:
        # if self.target_position[target_num] == 0:
        if not self._target_position[target_num]:
            return

        for index in range(len(self._tiles)):
            # FIX_ME: Сравнение с 0 заменить на if not:
            # if self.tiles[index] == 0:
            if not self._tiles[index]:
                self._tiles[index] = self._target_position[target_num]
                self._target_position[target_num] = 0
                break

        self._draw_tiles()
        self._check_game_status()

    def _validate_win(self):
        # /// <summary>
        # /// Проверяет, лежит ли каждый кусочек на правом поле строго на своем правильном месте.
        # /// </summary>
        # /// <remarks>
        # /// Выдает логический ответ в код: True (если пазл собран идеально верно) или False (если есть ошибки).
        # /// </remarks>

        return all(
            self._target_position[i] == i + 1
            for i in range(len(self._target_position))
        )

    def _check_game_status(self):
        # /// <summary>
        # /// Анализирует расстановку элементов после хода и выводит сообщение о выигрыше или проигрыше.
        # /// </summary>
        # /// <remarks>
        # /// Если игрок собрал всё правильно или совершил ошибку — прерывает игру и открывает всплывающее окно с результатом.
        # /// </remarks>

        if self._validate_win():
            self._show_message("Победа!", "Поздравляем! Вы собрали паззлы!")
        else:
            for index, tile in enumerate(self._target_position):
                # FIX_ME: Сравнение с 0 заменить на if tile:
                # if tile != 0 and tile != index + 1:
                if tile and tile != index + 1:
                    self._show_message(
                        "Ошибка!", "Вы проиграли :(\nПопробуйте ещё раз!"
                    )
                    break

    def _show_message(self, title, message):
        # /// <summary>
        # /// Создает и открывает красивое всплывающее окошко с текстом для игрока.
        # /// </summary>
        # /// <param name="title">
        # /// Строка — заголовок открывающегося окна.
        # /// </param>
        # /// <param name="message">
        # /// Строка — текст сообщения, который показывается пользователю.
        # /// </param>
        # /// <remarks>
        # /// Блокирует игровое поле и выводит по центру экрана модальное окно уведомления с кнопками.
        # /// </remarks>

        message_window = tk.Toplevel(self._root)
        message_window.title(title)
        message_window.resizable(False, False)
        message_window.transient(self._root)
        message_window.grab_set()

        x = self._root.winfo_x() + (self._root.winfo_width() // 2) - 175
        y = self._root.winfo_y() + (self._root.winfo_height() // 2) - 75
        message_window.geometry(f"350x150+{x}+{y}")

        tk.Label(
            message_window, text=message, fg="#354828", font=("Arial", 11)
        ).pack(pady=20, padx=10)

        button_frame = tk.Frame(message_window)
        button_frame.pack(pady=10)

        tk.Button(
            button_frame, text="Закрыть", fg="#354828",
            command=message_window.destroy, padx=20
        ).pack(side=tk.LEFT, padx=5)

        # FIX_ME: Длина строки
        tk.Button(
            button_frame, text="Новая игра", fg="#354828",
            command=lambda: [self._reset_game(), message_window.destroy()],
            padx=20
        ).pack(side=tk.LEFT, padx=5)

    def _reset_game(self):
        # /// <summary>
        # /// Полностью сбрасывает текущий прогресс игры и возвращает всё в исходное состояние.
        # /// </summary>
        # /// <remarks>
        # /// Полностью очищает поле сборки и заново перемешивает пазлы.
        # /// </remarks>

        self._tiles = [
            i for i in range(1, self._board_size * self._board_size + 1)
        ]
        self._target_position = [0] * (self._board_size * self._board_size)
        self._shuffle_tiles()
        self._draw_tiles()


if __name__ == "__main__":
    root = tk.Tk()
    game = PuzzleGame(root)
    root.mainloop()