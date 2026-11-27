
import pygame
import random
import sys

pygame.init()

# Window settings
WIDTH = 600
HEIGHT = 600
CELL = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 25)
big_font = pygame.font.SysFont("Arial", 45)

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLUE = (0, 100, 255)
RED = (255, 0, 0)

# Different food types and their weights
food_types = [
    {"color": GREEN, "weight": 1},
    {"color": BLUE, "weight": 3},
    {"color": RED, "weight": 5}
]

# Initial snake
snake = [(300, 300), (280, 300), (260, 300)]

# Initial movement direction
direction = (CELL, 0)

# Game variables
score = 0
speed = 4
game_over = False

# Food timer
FOOD_TIME = 10000  # Food disappears after 10 seconds
food = None
food_start_time = 0


def create_food():
    global food, food_start_time

    # Find a random position not occupied by the snake
    while True:
        x = random.randrange(0, WIDTH, CELL)
        y = random.randrange(0, HEIGHT, CELL)

        if (x, y) not in snake:
            break

    # Select a random food type
    food_type = random.choice(food_types)

    food = {
        "position": (x, y),
        "color": food_type["color"],
        "weight": food_type["weight"]
    }

    # Save the time when food appears
    food_start_time = pygame.time.get_ticks()


def reset_game():
    global snake, direction, score, speed, game_over

    # Restore initial game settings
    snake = [(300, 300), (280, 300), (260, 300)]
    direction = (CELL, 0)
    score = 0
    speed = 10
    game_over = False

    create_food()


def draw_snake():
    # Draw every part of the snake
    for part in snake:
        pygame.draw.rect(
            screen,
            GREEN,
            (part[0], part[1], CELL, CELL)
        )


def show_text(text, x, y):
    # Display text on the screen
    image = font.render(text, True, WHITE)
    screen.blit(image, (x, y))


# Create the first food
create_food()

running = True

while running:

    # Control game speed
    clock.tick(speed)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Handle keyboard input
        if event.type == pygame.KEYDOWN:

            # Change direction without allowing reverse movement
            if event.key == pygame.K_UP and direction != (0, CELL):
                direction = (0, -CELL)

            elif event.key == pygame.K_DOWN and direction != (0, -CELL):
                direction = (0, CELL)

            elif event.key == pygame.K_LEFT and direction != (CELL, 0):
                direction = (-CELL, 0)

            elif event.key == pygame.K_RIGHT and direction != (-CELL, 0):
                direction = (CELL, 0)

            # Restart the game
            elif event.key == pygame.K_r and game_over:
                reset_game()

    if not game_over:

        # Calculate the new head position
        head_x = snake[0][0] + direction[0]
        head_y = snake[0][1] + direction[1]
        new_head = (head_x, head_y)

        # Check collision with walls
        if (head_x < 0 or head_x >= WIDTH or
                head_y < 0 or head_y >= HEIGHT):

            game_over = True

        # Check collision with the snake body
        elif new_head in snake[:-1]:

            game_over = True

        else:

            # Move the snake
            snake.insert(0, new_head)

            # Check if the snake eats food
            if new_head == food["position"]:

                # Add food weight to score
                score += food["weight"]

                # Increase speed after eating food
                speed += 1

                # Create new food
                create_food()

            else:

                # Remove the last part to keep the same length
                snake.pop()

        # Check if food has disappeared
        current_time = pygame.time.get_ticks()

        if current_time - food_start_time >= FOOD_TIME:
            create_food()

    # Draw background
    screen.fill(BLACK)

    # Draw food
    if food:
        pygame.draw.rect(
            screen,
            food["color"],
            (
                food["position"][0],
                food["position"][1],
                CELL,
                CELL
            )
        )

    # Draw snake
    draw_snake()

    # Display score and speed
    show_text("Score: " + str(score), 10, 10)
    show_text("Speed: " + str(speed), 250, 10)

    # Display remaining food time
    if food and not game_over:

        remaining = max(
            0,
            (FOOD_TIME - (pygame.time.get_ticks() - food_start_time))
            // 1000
        )

        show_text("Food time: " + str(remaining), 420, 10)

    # Display Game Over screen
    if game_over:

        text = big_font.render("GAME OVER", True, RED)
        screen.blit(text, (160, 250))

        restart = font.render("Press R to restart", True, WHITE)
        screen.blit(restart, (190, 320))

    pygame.display.update()

pygame.quit()
sys.exit()
