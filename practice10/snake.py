
import pygame
import random

# Initialize pygame
pygame.init()

# Game window settings
WIDTH = 600
HEIGHT = 600
CELL_SIZE = 20

# Create the game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
GRAY = (100, 100, 100)

# Font for score and level
font = pygame.font.SysFont("Arial", 25)
big_font = pygame.font.SysFont("Arial", 50)

# Clock controls the game speed
clock = pygame.time.Clock()

# Game speed at the beginning
speed = 4

# Snake starts in the middle of the screen
snake = [(300, 300), (280, 300), (260, 300)]

# Initial movement direction: right
direction = (CELL_SIZE, 0)

# Food position
food = (400, 300)

# Score and level
score = 0
level = 1

# Game state
game_over = False


# Generate food in a random position
def generate_food():
    # Create all possible grid positions
    positions = []

    for x in range(0, WIDTH, CELL_SIZE):
        for y in range(0, HEIGHT, CELL_SIZE):
            positions.append((x, y))

    # Remove positions occupied by the snake
    for part in snake:
        if part in positions:
            positions.remove(part)

    # Choose a random free position
    return random.choice(positions)


# Main game loop
running = True

while running:

    # Handle events
    for event in pygame.event.get():

        # Close the game
        if event.type == pygame.QUIT:
            running = False

        # Handle keyboard input
        if event.type == pygame.KEYDOWN:

            # Restart after Game Over
            if game_over and event.key == pygame.K_r:
                snake = [(300, 300), (280, 300), (260, 300)]
                direction = (CELL_SIZE, 0)
                score = 0
                level = 1
                speed = 8
                food = generate_food()
                game_over = False

            # Change direction only when the game is running
            if not game_over:

                # Move up
                if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
                    direction = (0, -CELL_SIZE)

                # Move down
                elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
                    direction = (0, CELL_SIZE)

                # Move left
                elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
                    direction = (-CELL_SIZE, 0)

                # Move right
                elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
                    direction = (CELL_SIZE, 0)

    # Update the game if it is not over
    if not game_over:

        # Calculate the new head position
        head_x = snake[0][0] + direction[0]
        head_y = snake[0][1] + direction[1]
        new_head = (head_x, head_y)

        # Check wall collision
        if head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT:
            game_over = True

        # Check collision with the snake itself
        elif new_head in snake:
            game_over = True

        else:
            # Add the new head to the snake
            snake.insert(0, new_head)

            # Check if the snake eats food
            if new_head == food:

                # Increase score
                score += 1

                # Every 3 foods, increase the level
                level = score // 3 + 1

                # Increase speed with each level
                speed = 8 + (level - 1) * 2

                # Generate new food
                food = generate_food()

            else:
                # Remove the last part if food was not eaten
                snake.pop()

    # Draw background
    screen.fill(BLACK)

    # Draw the snake
    for part in snake:
        pygame.draw.rect(screen, GREEN, (part[0], part[1], CELL_SIZE, CELL_SIZE))

    # Draw food
    pygame.draw.rect(screen, RED, (food[0], food[1], CELL_SIZE, CELL_SIZE))

    # Display score
    score_text = font.render("Score: " + str(score), True, WHITE)
    screen.blit(score_text, (10, 10))

    # Display level
    level_text = font.render("Level: " + str(level), True, WHITE)
    screen.blit(level_text, (10, 40))

    # Display Game Over
    if game_over:
        game_over_text = big_font.render("GAME OVER", True, RED)
        restart_text = font.render("Press R to restart", True, WHITE)

        screen.blit(game_over_text, (150, 250))
        screen.blit(restart_text, (190, 320))

    # Update the display
    pygame.display.flip()

    # Control game speed
    clock.tick(speed)

# Close pygame
pygame.quit()
