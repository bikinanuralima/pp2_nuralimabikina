
import pygame
import random
import sys

pygame.init()

# Window settings
WIDTH = 500
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 25)
big_font = pygame.font.SysFont("Arial", 45)

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (100, 100, 100)
YELLOW = (255, 220, 0)
BLUE = (0, 100, 255)
RED = (255, 0, 0)
GREEN = (0, 200, 0)

# Player settings
player = pygame.Rect(220, 570, 50, 90)
player_speed = 6

# Enemy settings
enemies = []
enemy_speed = 5
enemy_timer = 0

# Coin settings
coins = []
coin_timer = 0

# Different coin weights
coin_types = [
    {"color": YELLOW, "weight": 1},
    {"color": BLUE, "weight": 3},
    {"color": RED, "weight": 5}
]

score = 0
game_over = False


def reset_game():
    global enemies, coins, enemy_speed
    global score, game_over, enemy_timer, coin_timer

    player.x = 220
    enemies = []
    coins = []
    enemy_speed = 5
    score = 0
    enemy_timer = 0
    coin_timer = 0
    game_over = False


def draw_player():
    pygame.draw.rect(screen, GREEN, player)


def create_enemy():
    # Create an enemy at a random horizontal position
    x = random.randint(50, WIDTH - 100)
    enemy = pygame.Rect(x, -100, 50, 90)
    enemies.append(enemy)


def create_coin():
    # Choose a random coin type
    coin_type = random.choice(coin_types)

    x = random.randint(30, WIDTH - 50)

    coin = {
        "rect": pygame.Rect(x, -30, 25, 25),
        "color": coin_type["color"],
        "weight": coin_type["weight"]
    }

    coins.append(coin)


def draw_coins():
    for coin in coins:
        pygame.draw.circle(
            screen,
            coin["color"],
            coin["rect"].center,
            12
        )


def show_text(text, x, y, color=WHITE):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))


running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Restart the game
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                reset_game()

    if not game_over:

        # Move player
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and player.left > 0:
            player.x -= player_speed

        if keys[pygame.K_RIGHT] and player.right < WIDTH:
            player.x += player_speed

        # Create enemies
        enemy_timer += 1

        if enemy_timer >= 50:
            create_enemy()
            enemy_timer = 0

        # Create coins
        coin_timer += 1

        if coin_timer >= 70:
            create_coin()
            coin_timer = 0

        # Move enemies
        for enemy in enemies:
            enemy.y += enemy_speed

            if player.colliderect(enemy):
                game_over = True

        # Remove enemies outside the screen
        enemies = [
            enemy for enemy in enemies
            if enemy.y < HEIGHT
        ]

        # Move coins and check collisions
        for coin in coins:
            coin["rect"].y += 5

            if player.colliderect(coin["rect"]):
                score += coin["weight"]
                coin["rect"].y = HEIGHT + 100

                # Increase enemy speed every 5 points
                if score // 5 > (score - coin["weight"]) // 5:
                    enemy_speed += 1

        # Remove collected and missed coins
        coins = [
            coin for coin in coins
            if coin["rect"].y < HEIGHT
        ]

    # Draw background
    screen.fill(GRAY)

    # Draw road lines
    for y in range(0, HEIGHT, 100):
        pygame.draw.rect(
            screen, WHITE,
            (WIDTH // 2 - 5, y, 10, 50)
        )

    # Draw player and enemies
    draw_player()

    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy)

    draw_coins()

    # Show score and enemy speed
    show_text("Score: " + str(score), 10, 10)
    show_text("Speed: " + str(enemy_speed), 350, 10)

    if game_over:
        text = big_font.render("GAME OVER", True, RED)
        screen.blit(text, (110, 280))

        restart = font.render("Press R to restart", True, WHITE)
        screen.blit(restart, (150, 350))

    pygame.display.update()

pygame.quit()
sys.exit()
