
import pygame
import sys

pygame.init()

# Window settings
WIDTH = 900
HEIGHT = 600
TOOLBAR_HEIGHT = 100

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Paint")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)

COLORS = [
    BLACK,
    (255, 0, 0),
    (0, 255, 0),
    (0, 0, 255),
    (255, 255, 0),
    (255, 165, 0),
    (255, 192, 203),
    WHITE
]

BRUSH_SIZES = [3, 6, 10, 15]

# Create drawing canvas
canvas = pygame.Surface((WIDTH, HEIGHT - TOOLBAR_HEIGHT))
canvas.fill(WHITE)

font = pygame.font.SysFont("Arial", 20)

# Current settings
current_color = BLACK
brush_size = 6
current_tool = "pencil"

drawing = False
start_pos = None
previous_pos = None

clock = pygame.time.Clock()


def draw_text(text, x, y):
    image = font.render(text, True, BLACK)
    screen.blit(image, (x, y))


def draw_toolbar():
    pygame.draw.rect(screen, GRAY, (0, 0, WIDTH, TOOLBAR_HEIGHT))

    # Tool buttons
    tools = ["Pencil", "Line", "Rect", "Circle", "Eraser"]

    for i, tool in enumerate(tools):
        x = 10 + i * 85
        pygame.draw.rect(screen, WHITE, (x, 10, 75, 30))

        if current_tool.lower() == tool.lower():
            pygame.draw.rect(screen, (100, 150, 255), (x, 10, 75, 30), 3)

        draw_text(tool, x + 5, 15)

    # Color buttons
    for i, color in enumerate(COLORS):
        x = 10 + i * 35
        pygame.draw.rect(screen, color, (x, 55, 25, 25))
        pygame.draw.rect(screen, BLACK, (x, 55, 25, 25), 1)

        if current_color == color:
            pygame.draw.rect(screen, (0, 150, 255), (x - 2, 53, 29, 29), 2)

    # Brush size buttons
    draw_text("Size:", 310, 55)

    for i, size in enumerate(BRUSH_SIZES):
        x = 365 + i * 40
        pygame.draw.circle(screen, BLACK, (x + 10, 68), size // 2)

        if brush_size == size:
            pygame.draw.circle(screen, (0, 150, 255), (x + 10, 68), 12, 2)


def draw_shape(surface, tool, color, start, end, width):
    x1, y1 = start
    x2, y2 = end

    left = min(x1, x2)
    top = min(y1, y2)
    shape_width = abs(x2 - x1)
    shape_height = abs(y2 - y1)

    if tool == "line":
        pygame.draw.line(surface, color, start, end, width)

    elif tool == "rect":
        pygame.draw.rect(
            surface, color,
            (left, top, shape_width, shape_height), width
        )

    elif tool == "circle":
        center = ((x1 + x2) // 2, (y1 + y2) // 2)
        radius = int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 / 2)

        if radius > 0:
            pygame.draw.circle(surface, color, center, radius, width)


def main():
    global current_color, brush_size, current_tool
    global drawing, start_pos, previous_pos

    running = True

    while running:
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            # Mouse button pressed
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos

                if y < TOOLBAR_HEIGHT:

                    # Select tool
                    tools = ["pencil", "line", "rect", "circle", "eraser"]

                    for i, tool in enumerate(tools):
                        if 10 + i * 85 <= x <= 85 + i * 85 and 10 <= y <= 40:
                            current_tool = tool

                    # Select color
                    for i, color in enumerate(COLORS):
                        if 10 + i * 35 <= x <= 35 + i * 35 and 55 <= y <= 80:
                            current_color = color

                    # Select brush size
                    for i, size in enumerate(BRUSH_SIZES):
                        if 365 + i * 40 <= x <= 390 + i * 40 and 55 <= y <= 80:
                            brush_size = size

                else:
                    drawing = True
                    start_pos = (x, y - TOOLBAR_HEIGHT)
                    previous_pos = start_pos

            # Mouse button released
            if event.type == pygame.MOUSEBUTTONUP:
                if drawing:
                    x, y = event.pos
                    end_pos = (x, y - TOOLBAR_HEIGHT)

                    if current_tool in ["line", "rect", "circle"]:
                        draw_shape(
                            canvas, current_tool,
                            current_color, start_pos,
                            end_pos, brush_size
                        )

                    drawing = False
                    start_pos = None
                    previous_pos = None

            # Mouse movement
            if event.type == pygame.MOUSEMOTION and drawing:
                x, y = event.pos

                if y >= TOOLBAR_HEIGHT:
                    current_pos = (x, y - TOOLBAR_HEIGHT)

                    if current_tool == "pencil":
                        pygame.draw.line(
                            canvas, current_color,
                            previous_pos, current_pos, brush_size
                        )

                    elif current_tool == "eraser":
                        pygame.draw.line(
                            canvas, WHITE,
                            previous_pos, current_pos, brush_size * 3
                        )

                    previous_pos = current_pos

        # Display canvas
        screen.fill(WHITE)
        screen.blit(canvas, (0, TOOLBAR_HEIGHT))

        # Preview for shapes while drawing
        if drawing and current_tool in ["line", "rect", "circle"]:
            preview = canvas.copy()
            x, y = mouse_pos
            end_pos = (x, y - TOOLBAR_HEIGHT)

            if y >= TOOLBAR_HEIGHT:
                draw_shape(
                    preview, current_tool,
                    current_color, start_pos,
                    end_pos, brush_size
                )

            screen.blit(preview, (0, TOOLBAR_HEIGHT))

        draw_toolbar()

        pygame.display.update()
        clock.tick(60)

    pygame.quit()
    sys.exit()


main()
