
import pygame
import sys
import math

pygame.init()

# Window settings
WIDTH = 1000
HEIGHT = 700
TOOLBAR_HEIGHT = 140

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 16)

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (210, 210, 210)
BLUE = (0, 120, 255)

COLORS = [
    BLACK, (255, 0, 0), (0, 180, 0),
    (0, 0, 255), (255, 220, 0),
    (255, 130, 0), (255, 105, 180),
    (128, 0, 128), WHITE
]

BRUSH_SIZES = [2, 5, 8, 12]

# Available tools
TOOLS = [
    "Pencil", "Line", "Rect", "Circle",
    "Square", "Right Tri", "Equi Tri",
    "Rhombus", "Eraser"
]

# Create drawing canvas
canvas = pygame.Surface((WIDTH, HEIGHT - TOOLBAR_HEIGHT))
canvas.fill(WHITE)

# Current settings
current_tool = "Pencil"
current_color = BLACK
brush_size = 5

drawing = False
start_pos = None
previous_pos = None


def draw_text(text, x, y):
    # Display text on the screen
    image = font.render(text, True, BLACK)
    screen.blit(image, (x, y))


def draw_toolbar():
    # Draw toolbar background
    pygame.draw.rect(screen, GRAY, (0, 0, WIDTH, TOOLBAR_HEIGHT))

    # Draw tool buttons
    for i, tool in enumerate(TOOLS):
        x = 10 + i * 108

        pygame.draw.rect(screen, WHITE, (x, 10, 100, 35))

        # Highlight selected tool
        if current_tool == tool:
            pygame.draw.rect(screen, BLUE, (x, 10, 100, 35), 3)

        draw_text(tool, x + 5, 20)

    # Draw color buttons
    for i, color in enumerate(COLORS):
        x = 10 + i * 40

        pygame.draw.rect(screen, color, (x, 60, 30, 30))
        pygame.draw.rect(screen, BLACK, (x, 60, 30, 30), 1)

        if current_color == color:
            pygame.draw.rect(screen, BLUE, (x - 2, 58, 34, 34), 2)

    # Draw brush size buttons
    draw_text("Brush size:", 410, 65)

    for i, size in enumerate(BRUSH_SIZES):
        x = 510 + i * 45

        pygame.draw.circle(screen, BLACK, (x + 10, 75), size)

        if brush_size == size:
            pygame.draw.circle(screen, BLUE, (x + 10, 75), 14, 2)


def draw_shape(surface, tool, color, start, end, width):
    x1, y1 = start
    x2, y2 = end

    left = min(x1, x2)
    top = min(y1, y2)
    shape_width = abs(x2 - x1)
    shape_height = abs(y2 - y1)

    # Draw a straight line
    if tool == "Line":
        pygame.draw.line(surface, color, start, end, width)

    # Draw a rectangle
    elif tool == "Rect":
        if shape_width > 0 and shape_height > 0:
            pygame.draw.rect(
                surface, color,
                (left, top, shape_width, shape_height), width
            )

    # Draw a square
    elif tool == "Square":
        side = min(shape_width, shape_height)

        square_x = x1 if x2 >= x1 else x1 - side
        square_y = y1 if y2 >= y1 else y1 - side

        pygame.draw.rect(
            surface, color,
            (square_x, square_y, side, side), width
        )

    # Draw a circle
    elif tool == "Circle":
        center = ((x1 + x2) // 2, (y1 + y2) // 2)

        radius = int(
            math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2) / 2
        )

        if radius > 0:
            pygame.draw.circle(surface, color, center, radius, width)

    # Draw a right triangle
    elif tool == "Right Tri":
        points = [
            (x1, y1),
            (x2, y2),
            (x1, y2)
        ]

        pygame.draw.polygon(surface, color, points, width)

    # Draw an equilateral triangle
    elif tool == "Equi Tri":
        side = abs(x2 - x1)
        triangle_height = side * math.sqrt(3) / 2

        if y1 < y2:
            apex_y = y2 - triangle_height
        else:
            apex_y = y2 + triangle_height

        points = [
            (x1, y2),
            (x2, y2),
            ((x1 + x2) // 2, int(apex_y))
        ]

        pygame.draw.polygon(surface, color, points, width)

    # Draw a rhombus
    elif tool == "Rhombus":
        points = [
            ((x1 + x2) // 2, y1),
            (x2, (y1 + y2) // 2),
            ((x1 + x2) // 2, y2),
            (x1, (y1 + y2) // 2)
        ]

        pygame.draw.polygon(surface, color, points, width)


running = True

while running:

    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Handle mouse click
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos

            if y < TOOLBAR_HEIGHT:

                # Select a drawing tool
                for i, tool in enumerate(TOOLS):
                    button_x = 10 + i * 108

                    if button_x <= x <= button_x + 100 and 10 <= y <= 45:
                        current_tool = tool

                # Select a color
                for i, color in enumerate(COLORS):
                    button_x = 10 + i * 40

                    if button_x <= x <= button_x + 30 and 60 <= y <= 90:
                        current_color = color

                # Select brush size
                for i, size in enumerate(BRUSH_SIZES):
                    button_x = 510 + i * 45

                    if button_x <= x <= button_x + 30 and 55 <= y <= 95:
                        brush_size = size

            else:
                # Start drawing on canvas
                drawing = True
                start_pos = (x, y - TOOLBAR_HEIGHT)
                previous_pos = start_pos

        # Handle mouse release
        if event.type == pygame.MOUSEBUTTONUP:
            if drawing:
                x, y = event.pos

                end_pos = (
                    max(0, min(WIDTH, x)),
                    max(0, min(HEIGHT - TOOLBAR_HEIGHT,
                               y - TOOLBAR_HEIGHT))
                )

                if current_tool in [
                    "Line", "Rect", "Circle", "Square",
                    "Right Tri", "Equi Tri", "Rhombus"
                ]:
                    draw_shape(
                        canvas, current_tool, current_color,
                        start_pos, end_pos, brush_size
                    )

                drawing = False
                start_pos = None
                previous_pos = None

        # Draw with pencil or eraser
        if event.type == pygame.MOUSEMOTION and drawing:
            x, y = event.pos

            if y >= TOOLBAR_HEIGHT:
                current_pos = (x, y - TOOLBAR_HEIGHT)

                if current_tool == "Pencil":
                    pygame.draw.line(
                        canvas, current_color,
                        previous_pos, current_pos, brush_size
                    )

                elif current_tool == "Eraser":
                    pygame.draw.line(
                        canvas, WHITE,
                        previous_pos, current_pos, brush_size * 3
                    )

                previous_pos = current_pos

    # Display canvas
    screen.fill(WHITE)
    screen.blit(canvas, (0, TOOLBAR_HEIGHT))

    # Show temporary shape preview while dragging
    if drawing and current_tool in [
        "Line", "Rect", "Circle", "Square",
        "Right Tri", "Equi Tri", "Rhombus"
    ]:
        preview = canvas.copy()

        x, y = mouse_pos

        if y >= TOOLBAR_HEIGHT:
            end_pos = (x, y - TOOLBAR_HEIGHT)

            draw_shape(
                preview, current_tool, current_color,
                start_pos, end_pos, brush_size
            )

        screen.blit(preview, (0, TOOLBAR_HEIGHT))

    # Draw toolbar on top
    draw_toolbar()

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
