
import pygame
import os
import datetime
import tools

# Размер окна
WIDTH = 1100
HEIGHT = 720

# Высота панели инструментов
TOOLBAR_HEIGHT = 112
CANVAS_RECT = pygame.Rect(
    0,
    TOOLBAR_HEIGHT,
    WIDTH,
    HEIGHT - TOOLBAR_HEIGHT
)

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (222, 226, 234)
BUTTON_COLOR = (245, 246, 250)
ACTIVE_COLOR = (120, 170, 245)
BORDER_COLOR = (90, 90, 100)

# Папка для сохранения рисунков
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAVE_DIR = os.path.join(BASE_DIR, "saves")

# Инструменты и клавиши для их выбора
TOOL_BUTTONS = [
    (tools.PENCIL, "Pencil", "p"),
    (tools.LINE, "Line", "l"),
    (tools.RECT, "Rect", "r"),
    (tools.SQUARE, "Square", "s"),
    (tools.CIRCLE, "Circle", "c"),
    (tools.RIGHT_TRI, "R-Tri", "g"),
    (tools.EQUI_TRI, "Eq-Tri", "e"),
    (tools.RHOMBUS, "Rhombus", "d"),
    (tools.ERASER, "Eraser", "x"),
    (tools.FILL, "Fill", "f"),
    (tools.TEXT, "Text", "t"),
    (tools.PICKER, "Picker", "i")
]

# Цветовая палитра
COLORS = [
    (0, 0, 0),
    (255, 255, 255),
    (128, 128, 128),
    (200, 30, 30),
    (255, 140, 0),
    (250, 220, 0),
    (40, 170, 60),
    (0, 110, 50),
    (0, 200, 220),
    (40, 90, 230),
    (20, 30, 120),
    (140, 60, 190),
    (240, 120, 180),
    (120, 70, 30),
    (245, 222, 179),
    (170, 215, 255)
]

# Размеры кисти
BRUSH_LABELS = {
    1: "S 2px",
    2: "M 5px",
    3: "L 10px",
    4: "XL 20px"
}


class PaintApp:

    def __init__(self):

        # Запускаем Pygame
        pygame.init()

        # Создаём окно
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Paint App")

        self.clock = pygame.time.Clock()

        # Создаём холст
        self.canvas = pygame.Surface(
            (WIDTH, HEIGHT - TOOLBAR_HEIGHT)
        )

        self.canvas.fill(WHITE)

        # Шрифт
        self.font = pygame.font.SysFont("arial", 15)

        # Начальные настройки
        self.current_tool = tools.PENCIL
        self.current_color = BLACK
        self.brush_size = 2

        # Переменные для рисования
        self.drawing = False
        self.start_position = None
        self.last_position = None
        self.mouse_position = None

        # Переменная для текста
        self.text_box = None

        # История рисунков для отмены действия
        self.history = []

        # Сообщение на экране
        self.message = ""
        self.message_time = 0

        # Создаём кнопки
        self.create_buttons()

    # Создание кнопок
    def create_buttons(self):

        self.tool_buttons = []

        for i in range(len(TOOL_BUTTONS)):

            button = pygame.Rect(
                10 + i * 90, 8, 84, 34
            )

            self.tool_buttons.append(button)

        self.color_buttons = []

        for i in range(len(COLORS)):

            button = pygame.Rect(
                10 + i * 34, 52, 30, 30
            )

            self.color_buttons.append(button)

        self.size_buttons = {}

        for size in (1, 2, 3, 4):

            button = pygame.Rect(
                580 + (size - 1) * 86,
                52,
                80,
                30
            )

            self.size_buttons[size] = button

    # Получение размера кисти
    def get_brush_width(self):

        if self.brush_size == 1:
            return 2

        elif self.brush_size == 2:
            return 5

        elif self.brush_size == 3:
            return 10
        else:
            return 20

    # Перевод координат мыши на холст
    def mouse_to_canvas(self, position):

        x = position[0]
        y = position[1] - TOOLBAR_HEIGHT

        return (x, y)

    # Перевод координат холста на экран
    def canvas_to_screen(self, position):

        x = position[0]
        y = position[1] + TOOLBAR_HEIGHT

        return (x, y)

    # Сохраняем копию холста перед изменением
    def save_history(self):

        self.history.append(self.canvas.copy())

        if len(self.history) > 30:
            self.history.pop(0)

    # Отмена последнего действия
    def undo(self):

        self.text_box = None
        self.drawing = False

        if len(self.history) > 0:

            self.canvas = self.history.pop()

            self.show_message("Undo")

    # Показываем сообщение
    def show_message(self, text):

        self.message = text

        self.message_time = pygame.time.get_ticks() + 3500

    # Выбираем инструмент
    def select_tool(self, tool):

        self.finish_text()

        self.drawing = False

        self.current_tool = tool

    # Завершаем ввод текста
    def finish_text(self):

        if self.text_box is None:
            return

        if self.text_box.content == "":
            self.text_box = None
            return

        self.save_history()

        font_size = 20

        if self.brush_size == 2:
            font_size = 32

        elif self.brush_size == 3:
            font_size = 48

        font = pygame.font.SysFont("arial", font_size)

        text_image = font.render(
            self.text_box.content,
            True,
            self.current_color
        )

        self.canvas.blit(text_image, self.text_box.pos)

        self.text_box = None

    # Сохранение рисунка
    def save_image(self):

        self.finish_text()

        os.makedirs(SAVE_DIR, exist_ok=True)

        current_time = datetime.datetime.now()

        file_name = current_time.strftime(
            "paint_%Y%m%d_%H%M%S.png"
        )

        file_path = os.path.join(SAVE_DIR, file_name)

        pygame.image.save(self.canvas, file_path)

        self.show_message("Image saved!")

    # Обработка событий
    def handle_events(self, event):

        if event.type == pygame.KEYDOWN:
            self.handle_keyboard(event)

        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:
                self.mouse_down(event.pos)

        elif event.type == pygame.MOUSEMOTION:
            self.mouse_move(event.pos)

        elif event.type == pygame.MOUSEBUTTONUP:

            if event.button == 1:
                self.mouse_up(event.pos)

    # Обработка клавиатуры
    def handle_keyboard(self, event):

        # Ctrl + S: сохранение
        if event.mod & (pygame.KMOD_CTRL | pygame.KMOD_META):

            if event.key == pygame.K_s:
                self.save_image()

            elif event.key == pygame.K_z:
                self.undo()

            return

        # Если пользователь вводит текст
        if self.text_box is not None:

            if event.key == pygame.K_RETURN:
                self.finish_text()

            elif event.key == pygame.K_ESCAPE:
                self.text_box = None

            elif event.key == pygame.K_BACKSPACE:

                self.text_box.content = (
                    self.text_box.content[:-1]
                )

            elif event.unicode and event.unicode.isprintable():

                self.text_box.content += event.unicode

            return

        # Выбор размера кисти
        if event.key == pygame.K_1:
            self.brush_size = 1

        elif event.key == pygame.K_2:
            self.brush_size = 2

        elif event.key == pygame.K_3:
            self.brush_size = 3
        
        elif event.key == pygame.K_4:
            self.brush_size = 4

        # Выбор инструмента по клавише
        else:

            for tool, label, key in TOOL_BUTTONS:

                if event.key == ord(key):

                    self.select_tool(tool)
                    break

    # Нажатие мыши
    def mouse_down(self, position):

        # Проверяем, нажали ли на панель
        if position[1] < TOOLBAR_HEIGHT:

            self.toolbar_click(position)
            return

        # Получаем координаты на холсте
        canvas_position = self.mouse_to_canvas(position)

        # Инструмент для текста
        if self.current_tool == tools.TEXT:

            self.finish_text()

            self.text_box = tools.TextBox(canvas_position)

            return

        # Инструмент заливки
        if self.current_tool == tools.FILL:

            self.save_history()

            tools.flood_fill(
                self.canvas,
                canvas_position,
                self.current_color
            )

            return

        # Инструмент выбора цвета
        if self.current_tool == tools.PICKER:

            self.current_color = tuple(
                self.canvas.get_at(canvas_position)
            )[:3]

            return

        # Начинаем рисование
        self.drawing = True

        self.start_position = canvas_position
        self.last_position = canvas_position
        self.mouse_position = canvas_position

        # Карандаш
        if self.current_tool == tools.PENCIL:

            self.save_history()

            tools.draw_dot(
                self.canvas,
                self.current_color,
                canvas_position,
                self.get_brush_width()
            )

        # Ластик
        elif self.current_tool == tools.ERASER:

            self.save_history()

            tools.draw_dot(
                self.canvas,
                WHITE,
                canvas_position,
                self.get_brush_width() * 3
            )

    # Движение мыши
    def mouse_move(self, position):

        canvas_position = self.mouse_to_canvas(position)

        self.mouse_position = canvas_position

        if not self.drawing:
            return

        # Рисование карандашом
        if self.current_tool == tools.PENCIL:

            tools.draw_line(
                self.canvas,
                self.current_color,
                self.last_position,
                canvas_position,
                self.get_brush_width()
            )

            self.last_position = canvas_position

        # Работа ластиком
        elif self.current_tool == tools.ERASER:

            tools.draw_line(
                self.canvas,
                WHITE,
                self.last_position,
                canvas_position,
                self.get_brush_width() * 3
            )

            self.last_position = canvas_position

    # Отпускание мыши
    def mouse_up(self, position):

        if not self.drawing:
            return

        self.drawing = False

        canvas_position = self.mouse_to_canvas(position)

        # Проверяем, выбран ли инструмент для фигур
        if self.current_tool in tools.SHAPE_TOOLS:

            if canvas_position != self.start_position:

                self.save_history()

                tools.draw_shape(
                    self.canvas,
                    self.current_tool,
                    self.current_color,
                    self.start_position,
                    canvas_position,
                    self.get_brush_width()
                )

    # Нажатие на панель инструментов
    def toolbar_click(self, position):

        # Выбор инструмента
        for i in range(len(self.tool_buttons)):

            if self.tool_buttons[i].collidepoint(position):

                selected_tool = TOOL_BUTTONS[i][0]

                self.select_tool(selected_tool)

                return

        # Выбор цвета
        for i in range(len(self.color_buttons)):

            if self.color_buttons[i].collidepoint(position):

                self.current_color = COLORS[i]

                return

        # Выбор размера кисти
        for size in self.size_buttons:

            if self.size_buttons[size].collidepoint(position):

                self.brush_size = size

                return

    # Отображение текста на экране
    def draw_text(self):

        if self.text_box is None:
            return

        font_size = 20

        if self.brush_size == 2:
            font_size = 32

        elif self.brush_size == 3:
            font_size = 48

        font = pygame.font.SysFont("arial", font_size)

        screen_position = self.canvas_to_screen(
            self.text_box.pos
        )

        text_image = font.render(
            self.text_box.content,
            True,
            self.current_color
        )

        self.screen.blit(text_image, screen_position)

    # Рисование панели инструментов
    def draw_toolbar(self):

        pygame.draw.rect(
            self.screen,
            GRAY,
            (0, 0, WIDTH, TOOLBAR_HEIGHT)
        )

        pygame.draw.line(
            self.screen,
            BORDER_COLOR,
            (0, TOOLBAR_HEIGHT - 1),
            (WIDTH, TOOLBAR_HEIGHT - 1),
            2
        )

        # Кнопки инструментов
        for i in range(len(TOOL_BUTTONS)):

            tool = TOOL_BUTTONS[i][0]
            label = TOOL_BUTTONS[i][1]

            if tool == self.current_tool:
                button_color = ACTIVE_COLOR
            else:
                button_color = BUTTON_COLOR

            pygame.draw.rect(
                self.screen,
                button_color,
                self.tool_buttons[i],
                border_radius=5
            )

            text_image = self.font.render(
                label,
                True,
                BLACK
            )

            self.screen.blit(
                text_image,
                text_image.get_rect(
                    center=self.tool_buttons[i].center
                )
            )

        # Цветовая палитра
        for i in range(len(COLORS)):

            pygame.draw.rect(
                self.screen,
                COLORS[i],
                self.color_buttons[i]
            )

            pygame.draw.rect(
                self.screen,
                BORDER_COLOR,
                self.color_buttons[i],
                1
            )

        # Кнопки размера кисти
        for size in self.size_buttons:

            if size == self.brush_size:
                button_color = ACTIVE_COLOR
            else:
                button_color = BUTTON_COLOR

            pygame.draw.rect(
                self.screen,
                button_color,
                self.size_buttons[size],
                border_radius=5
            )

            text_image = self.font.render(
                BRUSH_LABELS[size],
                True,
                BLACK
            )

            self.screen.blit(
                text_image,
                text_image.get_rect(
                    center=self.size_buttons[size].center
                )
            )

        # Текущий цвет
        pygame.draw.rect(
            self.screen,
            self.current_color,
            (860, 48, 40, 38)
        )

        # Информация об инструменте
        status = "Tool: {} | Brush: {}px".format(
            self.current_tool,
            self.get_brush_width()
        )

        text_image = self.font.render(
            status,
            True,
            BLACK
        )

        self.screen.blit(text_image, (10, 90))

        # Сообщение о сохранении
        if pygame.time.get_ticks() < self.message_time:

            message_image = self.font.render(
                self.message,
                True,
                (20, 110, 40)
            )

            self.screen.blit(message_image, (560, 90))

    # Отрисовка всего окна
    def draw(self):

        self.screen.fill(GRAY)

        # Показываем холст
        self.screen.blit(
            self.canvas,
            (0, TOOLBAR_HEIGHT)
        )

        # Ограничиваем предварительный просмотр холстом
        self.screen.set_clip(CANVAS_RECT)

        # Предварительный просмотр фигур
        if self.drawing and self.current_tool in tools.SHAPE_TOOLS:

            tools.draw_shape(
                self.screen,
                self.current_tool,
                self.current_color,
                self.canvas_to_screen(self.start_position),
                self.canvas_to_screen(self.mouse_position),
                self.get_brush_width()
            )

        # Предварительный просмотр текста
        self.draw_text()

        self.screen.set_clip(None)

        # Показываем панель инструментов
        self.draw_toolbar()

        pygame.display.flip()

    # Главный цикл программы
    def run(self):

        running = True

        while running:

            # Получаем события
            events = pygame.event.get()

            for event in events:

                if event.type == pygame.QUIT:
                    running = False

                else:
                    self.handle_events(event)

            # Обновляем экран
            self.draw()

            self.clock.tick(60)

        pygame.quit()


# Запуск приложения
if __name__ == "__main__":

    app = PaintApp()

    app.run()
