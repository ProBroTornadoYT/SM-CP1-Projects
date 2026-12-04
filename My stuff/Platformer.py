import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Platformer")
clock = pygame.time.Clock()

# Colors
SKY_BLUE = (135, 206, 235)
GREEN = (50, 200, 50)
RED = (220, 50, 50)
GOLD = (255, 215, 0)
WHITE = (255, 255, 255)

# Player setup (x, y, width, height)
player = pygame.Rect(100, 450, 40, 40)
vel_y = 0
gravity = 0.8
jump_strength = -16
speed = 5
on_ground = False

# Platforms (x, y, width, height)
platforms = [
    pygame.Rect(0, 550, 800, 50),    # Main ground
    pygame.Rect(150, 430, 150, 20),  # Low platform
    pygame.Rect(400, 330, 150, 20),  # Mid platform
    pygame.Rect(180, 220, 150, 20),  # High platform
    pygame.Rect(500, 150, 150, 20)   # Top platform
]

# Collectible Coins (x, y, width, height)
coins = [
    pygame.Rect(215, 390, 20, 20),
    pygame.Rect(465, 290, 20, 20),
    pygame.Rect(245, 180, 20, 20),
    pygame.Rect(565, 110, 20, 20)
]

score = 0
font = pygame.font.SysFont(None, 36)

# Main Game Loop
while True:
    # 1. Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 2. Horizontal Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player.x -= speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player.x += speed

    # Keep player inside screen edges
    player.x = max(0, min(WIDTH - player.width, player.x))

    # 3. Jumping & Gravity
    if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and on_ground:
        vel_y = jump_strength
        on_ground = False

    vel_y += gravity
    player.y += vel_y

    # 4. Platform Collisions (landing on top)
    on_ground = False
    for plat in platforms:
        if player.colliderect(plat) and vel_y > 0:
            # Check if player was above the platform before falling into it
            if player.bottom - vel_y <= plat.top + 10:
                player.bottom = plat.top
                vel_y = 0
                on_ground = True

    # 5. Coin Collection
    for coin in coins[:]:
        if player.colliderect(coin):
            coins.remove(coin)
            score += 1

    # 6. Drawing Everything
    screen.fill(SKY_BLUE)

    for plat in platforms:
        pygame.draw.rect(screen, GREEN, plat)

    for coin in coins:
        pygame.draw.ellipse(screen, GOLD, coin)

    pygame.draw.rect(screen, RED, player)

    # Display Score / Win Text
    if len(coins) == 0:
        text = font.render("You collected all the coins!", True, WHITE)
    else:
        text = font.render(f"Coins: {score}", True, WHITE)
    screen.blit(text, (20, 20))

    # Refresh display at 60 FPS
    pygame.display.flip()
    clock.tick(60)

