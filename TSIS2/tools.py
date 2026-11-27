
import pygame
import math


# Названия инструментов
PENCIL = "pencil"
LINE = "line"
RECT = "rect"
SQUARE = "square"
CIRCLE = "circle"
RIGHT_TRI = "right_tri"
EQUI_TRI = "equi_tri"
RHOMBUS = "rhombus"
ERASER = "eraser"
FILL = "fill"
TEXT = "text"
PICKER = "picker"


# Фигуры, которые можно рисовать мышью
SHAPE_TOOLS = (
    LINE,
    RECT,
    SQUARE,
    CIRCLE,
    RIGHT_TRI,
    EQUI_TRI,
    RHOMBUS
)


# Размеры кисти
BRUSH_SIZES = {
    1: 2,
    2: 5,
    3: 10,
    4: 20
}

# Размер ластика больше кисти в 3 раза
ERASER_FACTOR = 3

# Размеры текста
TEXT_SIZES = {
    1: 20,
    2: 32,
    3: 48
}


# --------------------------------
# DRAWING DOT
# --------------------------------

# Рисуем одну точку
def draw_dot(surface, color, position, width):

    x = int(position[0])
    y = int(position[1])

    radius = max(1, width // 2)

    pygame.draw.circle(
        surface,
        color,
        (x, y),
        radius
    )


# --------------------------------
# DRAWING LINE
# --------------------------------

# Рисуем линию
def draw_line(surface, color, start, end, width):

    start_x = int(start[0])
    start_y = int(start[1])

    end_x = int(end[0])
    end_y = int(end[1])

    start_point = (start_x, start_y)
    end_point = (end_x, end_y)

    pygame.draw.line(
        surface,
        color,
        start_point,
        end_point,
        width
    )

    # Добавляем круглые концы линии
    if width > 1:

        radius = max(1, width // 2)

        pygame.draw.circle(surface, color, start_point, radius)
        pygame.draw.circle(surface, color, end_point, radius)


# --------------------------------
# DRAWING POLYGON
# --------------------------------

# Рисуем контур фигуры
def draw_polygon_outline(surface, color, points, width):

    new_points = []

    for point in points:

        x = int(point[0])
        y = int(point[1])

        new_points.append((x, y))

    # True означает, что последняя точка соединяется с первой
    pygame.draw.lines(
        surface,
        color,
        True,
        new_points,
        width
    )

    # Делаем углы округлыми
    if width > 1:

        radius = max(1, width // 2)

        for point in new_points:

            pygame.draw.circle(
                surface,
                color,
                point,
                radius
            )


# --------------------------------
# CALCULATING SHAPE POINTS
# --------------------------------

# Рассчитываем координаты углов фигур
def shape_points(tool, start, end):

    x1 = start[0]
    y1 = start[1]

    x2 = end[0]
    y2 = end[1]

    difference_x = x2 - x1
    difference_y = y2 - y1

    # ПРЯМОУГОЛЬНИК
    if tool == RECT:

        if difference_x == 0 or difference_y == 0:
            return []

        return [
            (x1, y1),
            (x2, y1),
            (x2, y2),
            (x1, y2)
        ]

    # КВАДРАТ
    elif tool == SQUARE:

        side = max(
            abs(difference_x),
            abs(difference_y)
        )

        if side == 0:
            return []

        if difference_x >= 0:
            direction_x = 1
        else:
            direction_x = -1

        if difference_y >= 0:
            direction_y = 1
        else:
            direction_y = -1

        end_x = x1 + direction_x * side
        end_y = y1 + direction_y * side

        return [
            (x1, y1),
            (end_x, y1),
            (end_x, end_y),
            (x1, end_y)
        ]

    # ПРЯМОУГОЛЬНЫЙ ТРЕУГОЛЬНИК
    elif tool == RIGHT_TRI:

        if difference_x == 0 or difference_y == 0:
            return []

        return [
            (x1, y1),
            (x1, y2),
            (x2, y2)
        ]

    # РАВНОСТОРОННИЙ ТРЕУГОЛЬНИК
    elif tool == EQUI_TRI:

        side = abs(difference_x)

        if side == 0:
            return []

        height = side * math.sqrt(3) / 2

        if difference_y >= 0:
            direction = 1
        else:
            direction = -1

        return [
            ((x1 + x2) / 2, y1),
            (x2, y1 + direction * height),
            (x1, y1 + direction * height)
        ]

    # РОМБ
    elif tool == RHOMBUS:

        if difference_x == 0 or difference_y == 0:
            return []

        center_x = (x1 + x2) / 2
        center_y = (y1 + y2) / 2

        return [
            (center_x, min(y1, y2)),
            (max(x1, x2), center_y),
            (center_x, max(y1, y2)),
            (min(x1, x2), center_y)
        ]

    return []


# --------------------------------
# DRAWING SHAPES
# --------------------------------

# Выбираем и рисуем нужную фигуру
def draw_shape(surface, tool, color, start, end, width):

    # ЛИНИЯ
    if tool == LINE:

        draw_line(
            surface,
            color,
            start,
            end,
            width
        )

    # КРУГ
    elif tool == CIRCLE:

        difference_x = end[0] - start[0]
        difference_y = end[1] - start[1]

        radius = int(
            math.sqrt(
                difference_x ** 2 + difference_y ** 2
            )
        )

        if radius >= 1:

            center = (
                int(start[0]),
                int(start[1])
            )

            pygame.draw.circle(
                surface,
                color,
                center,
                radius,
                min(width, radius)
            )

    # ОСТАЛЬНЫЕ ФИГУРЫ
    else:

        points = shape_points(tool, start, end)

        if len(points) > 0:

            draw_polygon_outline(
                surface,
                color,
                points,
                width
            )


# --------------------------------
# GET PIXEL COLOR
# --------------------------------

# Получаем цвет пикселя
def get_pixel_color(surface, x, y):

    pixel = surface.get_at((x, y))

    return (pixel[0], pixel[1], pixel[2])


# --------------------------------
# FLOOD FILL
# --------------------------------

# Закрашиваем область выбранным цветом
def flood_fill(surface, position, new_color):

    # Получаем размер холста
    canvas_width = surface.get_width()
    canvas_height = surface.get_height()

    x = int(position[0])
    y = int(position[1])

    # Проверяем, находится ли точка внутри холста
    if x < 0 or x >= canvas_width:
        return

    if y < 0 or y >= canvas_height:
        return

    # Получаем старый цвет и новый цвет
    old_color = get_pixel_color(surface, x, y)

    new_color = tuple(new_color)[:3]

    # Если цвета одинаковые, заливка не нужна
    if old_color == new_color:
        return

    # Список точек, которые нужно проверить
    points_to_check = [(x, y)]

    while len(points_to_check) > 0:

        # Берём последнюю точку из списка
        current_point = points_to_check.pop()

        x = current_point[0]
        y = current_point[1]

        # Если цвет уже изменился, пропускаем точку
        if get_pixel_color(surface, x, y) != old_color:
            continue

        # Ищем левую границу области
        left = x

        while left > 0:

            color = get_pixel_color(surface, left - 1, y)

            if color != old_color:
                break

            left -= 1

        # Ищем правую границу области
        right = x

        while right < canvas_width - 1:

            color = get_pixel_color(surface, right + 1, y)

            if color != old_color:
                break

            right += 1

        # Закрашиваем все пиксели между границами
        for pixel_x in range(left, right + 1):

            surface.set_at(
                (pixel_x, y),
                new_color
            )

        # Проверяем строку сверху и снизу
        for next_y in (y - 1, y + 1):

            if next_y < 0 or next_y >= canvas_height:
                continue

            # Ищем все отдельные участки старого цвета
            in_area = False

            for pixel_x in range(left, right + 1):

                color = get_pixel_color(
                    surface,
                    pixel_x,
                    next_y
                )

                if color == old_color:

                    if not in_area:

                        points_to_check.append(
                            (pixel_x, next_y)
                        )

                        in_area = True

                else:
                    in_area = False


# --------------------------------
# TEXT BOX
# --------------------------------

# Хранит текст и его положение на холсте
class TextBox:

    def __init__(self, position):

        self.pos = (
            int(position[0]),
            int(position[1])
        )

        # Сначала текст пустой
        self.content = ""
