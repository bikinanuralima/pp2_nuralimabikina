
import pygame
import random

# Initialize pygame
pygame.init()

# Window settings
WIDTH = 500
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer Game")

clock = pygame.time.Clock()

# Colors
GREEN = (40, 150, 40)
DARK_GREEN = (20, 100, 20)
GRAY = (70, 70, 70)
WHITE = (255, 255, 255)
RED = (220, 30, 30)
BLUE = (30, 100, 230)
YELLOW = (255, 220, 0)
BLACK = (0, 0, 0)

# Fonts
font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 50)

# Road settings
ROAD_WIDTH = 300
ROAD_LEFT = (WIDTH - ROAD_WIDTH) // 2
ROAD_RIGHT = ROAD_LEFT + ROAD_WIDTH

# Player car settings
CAR_WIDTH = 40
CAR_HEIGHT = 70
player_x = WIDTH // 2 - CAR_WIDTH // 2
player_y = HEIGHT - 120
player_speed = 6

# Enemy settings
enemy_width = 40
enemy_height = 70
enemy_speed = 5

# Coin settings
coin_size = 20
coins = 0

# Lists for game objects
enemies = []
coin_list = []

# Timers
enemy_timer = 0
coin_timer = 0

# Road line movement
line_y = 0

# Game state
game_over = False


# Create a new enemy car
def create_enemy():
    # Choose a random position inside the road
    x = random.randint(ROAD_LEFT + 10, ROAD_RIGHT - enemy_width - 10)
    y = -enemy_height

    # Create enemy rectangle
    enemy = pygame.Rect(x, y, enemy_width, enemy_height)

    return enemy


# Create a new coin
def create_coin():
    # Choose a random position inside the road
    x = random.randint(ROAD_LEFT + 10, ROAD_RIGHT - coin_size - 10)
    y = -coin_size

    # Create coin rectangle
    coin = pygame.Rect(x, y, coin_size, coin_size)

    return coin


# Draw a car
def draw_car(x, y, color):
    # Main body of the car
    pygame.draw.rect(screen, color, (x, y, CAR_WIDTH, CAR_HEIGHT))

    # Car windows
    pygame.draw.rect(screen, BLACK, (x + 7, y + 10, 26, 18))
    pygame.draw.rect(screen, BLACK, (x + 7, y + 42, 26, 15))

    # Wheels
    pygame.draw.rect(screen, BLACK, (x - 5, y + 10, 5, 15))
    pygame.draw.rect(screen, BLACK, (x + CAR_WIDTH, y + 10, 5, 15))
    pygame.draw.rect(screen, BLACK, (x - 5, y + 45, 5, 15))
    pygame.draw.rect(screen, BLACK, (x + CAR_WIDTH, y + 45, 5, 15))


# Reset the game
def restart_game():
    global player_x, enemies, coin_list
    global coins, enemy_timer, coin_timer
    global enemy_speed, line_y, game_over

    # Reset player position
    player_x = WIDTH // 2 - CAR_WIDTH // 2

    # Remove all enemies and coins
    enemies = []
    coin_list = []

    # Reset score and timers
    coins = 0
    enemy_timer = 0
    coin_timer = 0

    # Reset speed
    enemy_speed = 5

    # Reset road animation
    line_y = 0

    # Start the game again
    game_over = False


# Main game loop
running = True

while running:

    # Check events
    for event in pygame.event.get():

        # Close the window
        if event.type == pygame.QUIT:
            running = False

        # Restart after Game Over
        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart_game()

    # Game logic runs only when the game is not over
    if not game_over:

        # Get pressed keys
        keys = pygame.key.get_pressed()

        # Move player left
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player_x -= player_speed

        # Move player right
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player_x += player_speed

        # Keep player inside the road
        if player_x < ROAD_LEFT:
            player_x = ROAD_LEFT

        if player_x + CAR_WIDTH > ROAD_RIGHT:
            player_x = ROAD_RIGHT - CAR_WIDTH

        # Create player rectangle for collision detection
        player_rect = pygame.Rect(
            player_x, player_y, CAR_WIDTH, CAR_HEIGHT
        )

        # Move road lines
        line_y += enemy_speed

        if line_y >= 40:
            line_y = 0

        # Enemy timer
        enemy_timer += 1

        # Create a new enemy every 50 frames
        if enemy_timer >= 50:
            enemies.append(create_enemy())
            enemy_timer = 0

        # Coin timer
        coin_timer += 1

        # Create a new coin every 80 frames
        if coin_timer >= 80:
            coin_list.append(create_coin())
            coin_timer = 0

        # Move enemies
        for enemy in enemies:
            enemy.y += enemy_speed

        # Move coins
        for coin in coin_list:
            coin.y += enemy_speed

        # Remove enemies that leave the screen
        enemies = [enemy for enemy in enemies if enemy.y < HEIGHT]

        # Remove coins that leave the screen
        coin_list = [coin for coin in coin_list if coin.y < HEIGHT]

        # Check collision with enemies
        for enemy in enemies:
            if player_rect.colliderect(enemy):
                game_over = True

        # Check collision with coins
        for coin in coin_list:
            if player_rect.colliderect(coin):
                coins += 1

                # Remove collected coin
                coin_list.remove(coin)

                # Increase difficulty every 5 coins
                if coins % 5 == 0:
                    enemy_speed += 1

                # Only collect one coin per frame
                break

    # ---------------- DRAWING ----------------

    # Draw grass background
    screen.fill(GREEN)

    # Draw road
    pygame.draw.rect(
        screen, GRAY,
        (ROAD_LEFT, 0, ROAD_WIDTH, HEIGHT)
    )

    # Draw road borders
    pygame.draw.rect(screen, WHITE, (ROAD_LEFT, 0, 5, HEIGHT))
    pygame.draw.rect(screen, WHITE, (ROAD_RIGHT - 5, 0, 5, HEIGHT))

    # Draw moving road lines
    for y in range(-40, HEIGHT, 80):
        pygame.draw.rect(
            screen,
            WHITE,
            (WIDTH // 2 - 5, y + line_y, 10, 40)
        )

    # Draw player car
    draw_car(player_x, player_y, BLUE)

    # Draw enemy cars
    for enemy in enemies:
        draw_car(enemy.x, enemy.y, RED)

    # Draw coins
    for coin in coin_list:
        pygame.draw.circle(
            screen, YELLOW,
            coin.center, coin_size // 2
        )

        # Draw a small circle inside the coin
        pygame.draw.circle(
            screen, WHITE,
            coin.center, 5
        )

    # Display coin counter in the top right corner
    coin_text = font.render("Coins: " + str(coins), True, WHITE)
    screen.blit(
        coin_text,
        (WIDTH - coin_text.get_width() - 10, 10)
    )

    # Display speed
    speed_text = font.render("Speed: " + str(enemy_speed), True, WHITE)
    screen.blit(speed_text, (10, 10))

    # Game Over screen
    if game_over:

        # Dark overlay
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        # Display Game Over
        game_over_text = big_font.render("GAME OVER", True, RED)

        screen.blit(
            game_over_text,
            (
                WIDTH // 2 - game_over_text.get_width() // 2,
                HEIGHT // 2 - 60
            )
        )

        # Display collected coins
        final_score = font.render(
            "Coins collected: " + str(coins),
            True, WHITE
        )

        screen.blit(
            final_score,
            (
                WIDTH // 2 - final_score.get_width() // 2,
                HEIGHT // 2
            )
        )

        # Display restart instruction
        restart_text = font.render("Press R to restart", True, WHITE)

        screen.blit(
            restart_text,
            (
                WIDTH // 2 - restart_text.get_width() // 2,
                HEIGHT // 2 + 50
            )
        )

    # Update display
    pygame.display.update()

    # Set FPS
    clock.tick(60)

# Close pygame
pygame.quit()
