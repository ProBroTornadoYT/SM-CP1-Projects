import math
import random
import sys
import pygame

# Initialize Pygame
pygame.init()

# Screen & Clock Settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Platformer: Boss Edition")
clock = pygame.time.Clock()

# Color Palette
SKY_BLUE = (135, 206, 235)
SUNSET_ORANGE = (255, 140, 90)
DARK_CAVE = (35, 30, 50)
FOREST_TEAL = (45, 110, 105)
VOLCANO_RED = (65, 20, 20)
CYBER_VOID = (18, 12, 36)

GREEN = (50, 200, 50)
DARK_GREEN = (30, 140, 30)
STONE_GRAY = (120, 125, 135)
CRUMBLE_BROWN = (160, 110, 60)
MOVING_BLUE = (70, 160, 230)
SPRING_PINK = (255, 80, 180)
LAVA_ORANGE = (255, 70, 10)
SPIKE_SILVER = (200, 205, 215)

RED = (220, 50, 50)
GOLD = (255, 215, 0)
WHITE = (255, 255, 255)
BLACK = (15, 15, 20)
PURPLE = (160, 60, 230)
CYAN = (0, 240, 255)
HEART_RED = (240, 40, 70)

# Fonts
font_sm = pygame.font.SysFont(None, 24)
font_md = pygame.font.SysFont(None, 36)
font_lg = pygame.font.SysFont(None, 64)


# --- PARTICLE SYSTEM ---
class Particle:

    def __init__(self, x, y, color, vx, vy, life, size=5):
        self.x = x
        self.y = y
        self.color = color
        self.vx = vx
        self.vy = vy
        self.life = life
        self.max_life = life
        self.size = size

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.15
        self.life -= 1

    def draw(self, surf, ox=0, oy=0):
        if self.life > 0:
            r = max(1, int(self.size * (self.life / self.max_life)))
            pygame.draw.circle(
                surf, self.color, (int(self.x + ox), int(self.y + oy)), r
            )


def spawn_burst(particles, x, y, color, count=12, speed=4, size=5):
    for _ in range(count):
        ang = random.uniform(0, math.pi * 2)
        spd = random.uniform(1, speed)
        particles.append(
            Particle(
                x,
                y,
                color,
                math.cos(ang) * spd,
                math.sin(ang) * spd - 1,
                random.randint(15, 30),
                size,
            )
        )


# --- LEVEL BUILDER ---
def load_level(lvl_num):
    """Returns dictionary containing all objects for levels 1 through 6."""
    data = {
        "bg": SKY_BLUE,
        "name": f"Level {lvl_num}",
        "spawn": (80, 450),
        "platforms": [],  # [Rect, type] -> 'solid', 'moving_h', 'moving_v', 'crumble', 'spring'
        "moving_meta": [],  # dict per platform for range/speed/timers
        "coins": [],
        "hazards": [],  # [Rect, type] -> 'lava', 'spike'
        "enemies": [],  # dicts
        "powerups": [],  # [Rect, kind] -> 'heart', 'rapid', 'speed'
        "portal": pygame.Rect(720, 80, 45, 65),
        "boss": None,
    }

    def add_plat(
        x, y, w, h, ptype="solid", move_range=0, move_speed=0, axis="x"
    ):
        rect = pygame.Rect(x, y, w, h)
        data["platforms"].append([rect, ptype])
        data["moving_meta"].append({
            "orig_x": x,
            "orig_y": y,
            "range": move_range,
            "speed": move_speed,
            "axis": axis,
            "dir": 1,
            "dx": 0,
            "dy": 0,
            "timer": 0,
            "broken": False,
        })

    if lvl_num == 1:
        data["name"] = "Level 1: Sunny Meadow"
        data["bg"] = SKY_BLUE
        add_plat(0, 550, 800, 50)
        add_plat(150, 430, 150, 20)
        add_plat(400, 330, 150, 20)
        add_plat(180, 220, 150, 20)
        add_plat(500, 150, 260, 20)
        data["coins"] = [
            pygame.Rect(215, 390, 20, 20),
            pygame.Rect(465, 290, 20, 20),
            pygame.Rect(245, 180, 20, 20),
            pygame.Rect(565, 110, 20, 20),
        ]
        data["enemies"].append({
            "rect": pygame.Rect(430, 295, 35, 35),
            "vx": 2,
            "min_x": 400,
            "max_x": 550,
            "type": "walker",
            "hp": 1,
        })
        data["portal"] = pygame.Rect(700, 85, 45, 65)

    elif lvl_num == 2:
        data["name"] = "Level 2: Sky Bridges"
        data["bg"] = SUNSET_ORANGE
        add_plat(0, 550, 220, 50)
        add_plat(580, 550, 220, 50)
        data["hazards"].append([pygame.Rect(220, 570, 360, 30), "lava"])
        add_plat(240, 450, 120, 20, "moving_h", 140, 2.5, "x")
        add_plat(500, 350, 110, 20, "crumble")
        add_plat(260, 260, 110, 20, "crumble")
        add_plat(620, 490, 50, 15, "spring")
        add_plat(80, 170, 180, 20)
        add_plat(480, 140, 260, 20)
        data["coins"] = [
            pygame.Rect(310, 400, 20, 20),
            pygame.Rect(545, 310, 20, 20),
            pygame.Rect(305, 220, 20, 20),
            pygame.Rect(150, 130, 20, 20),
            pygame.Rect(540, 100, 20, 20),
        ]
        data["enemies"].append({
            "rect": pygame.Rect(100, 135, 35, 35),
            "vx": 2,
            "min_x": 80,
            "max_x": 260,
            "type": "walker",
            "hp": 1,
        })
        data["enemies"].append({
            "rect": pygame.Rect(400, 200, 36, 28),
            "vx": 2.5,
            "min_x": 150,
            "max_x": 650,
            "type": "flyer",
            "hp": 1,
            "base_y": 200,
        })
        data["powerups"].append([pygame.Rect(635, 515, 24, 24), "rapid"])
        data["portal"] = pygame.Rect(680, 75, 45, 65)

    elif lvl_num == 3:
        data["name"] = "Level 3: BOSS - Stone Golem"
        data["bg"] = DARK_CAVE
        add_plat(0, 550, 800, 50)
        add_plat(90, 400, 150, 20)
        add_plat(560, 400, 150, 20)
        add_plat(310, 280, 180, 20)
        data["coins"] = [
            pygame.Rect(155, 360, 20, 20),
            pygame.Rect(625, 360, 20, 20),
            pygame.Rect(390, 240, 20, 20),
        ]
        data["powerups"].append([pygame.Rect(388, 515, 24, 24), "heart"])
        data["portal"] = pygame.Rect(378, 215, 45, 65)
        data["boss"] = {
            "name": "STONE GOLEM",
            "rect": pygame.Rect(580, 440, 95, 110),
            "hp": 18,
            "max_hp": 18,
            "vx": -3,
            "vy": 0,
            "state": "patrol",
            "timer": 90,
            "flash": 0,
            "kind": "golem",
        }

    elif lvl_num == 4:
        data["name"] = "Level 4: Emerald Canopy"
        data["bg"] = FOREST_TEAL
        add_plat(0, 550, 180, 50)
        add_plat(230, 480, 45, 15, "spring")
        add_plat(350, 340, 120, 20, "moving_v", 150, 2.2, "y")
        add_plat(550, 240, 140, 20)
        add_plat(180, 200, 130, 20, "crumble")
        add_plat(40, 130, 120, 20)
        add_plat(580, 490, 220, 60)
        data["hazards"].append([pygame.Rect(180, 575, 400, 25), "lava"])
        data["hazards"].append([pygame.Rect(620, 472, 60, 18), "spike"])
        data["coins"] = [
            pygame.Rect(242, 320, 20, 20),
            pygame.Rect(610, 200, 20, 20),
            pygame.Rect(235, 160, 20, 20),
            pygame.Rect(730, 450, 20, 20),
            pygame.Rect(90, 90, 20, 20),
        ]
        data["enemies"].append({
            "rect": pygame.Rect(560, 205, 35, 35),
            "vx": 2.2,
            "min_x": 550,
            "max_x": 690,
            "type": "walker",
            "hp": 2,
        })
        data["enemies"].append({
            "rect": pygame.Rect(300, 140, 36, 28),
            "vx": 3,
            "min_x": 100,
            "max_x": 700,
            "type": "flyer",
            "hp": 1,
            "base_y": 140,
        })
        data["powerups"].append([pygame.Rect(740, 455, 24, 24), "speed"])
        data["portal"] = pygame.Rect(75, 65, 45, 65)

    elif lvl_num == 5:
        data["name"] = "Level 5: Magma Fortress"
        data["bg"] = VOLCANO_RED
        add_plat(0, 550, 150, 50)
        data["hazards"].append([pygame.Rect(150, 570, 650, 30), "lava"])
        add_plat(190, 470, 100, 20, "crumble")
        add_plat(350, 410, 100, 20, "moving_h", 130, 3.2, "x")
        add_plat(620, 350, 120, 20)
        data["hazards"].append([pygame.Rect(655, 332, 45, 18), "spike"])
        add_plat(420, 260, 100, 20, "crumble")
        add_plat(200, 210, 110, 20, "moving_v", 90, 2.5, "y")
        add_plat(380, 120, 360, 20)
        data["coins"] = [
            pygame.Rect(230, 430, 20, 20),
            pygame.Rect(420, 360, 20, 20),
            pygame.Rect(710, 310, 20, 20),
            pygame.Rect(245, 140, 20, 20),
            pygame.Rect(520, 80, 20, 20),
        ]
        data["enemies"].append({
            "rect": pygame.Rect(400, 85, 35, 35),
            "vx": 3,
            "min_x": 380,
            "max_x": 650,
            "type": "walker",
            "hp": 2,
        })
        data["enemies"].append({
            "rect": pygame.Rect(250, 290, 36, 28),
            "vx": 3.5,
            "min_x": 120,
            "max_x": 720,
            "type": "flyer",
            "hp": 2,
            "base_y": 290,
        })
        data["powerups"].append([pygame.Rect(450, 225, 24, 24), "heart"])
        data["portal"] = pygame.Rect(685, 55, 45, 65)

    elif lvl_num == 6:
        data["name"] = "Level 6: FINAL BOSS - Cyber Overlord"
        data["bg"] = CYBER_VOID
        add_plat(0, 550, 800, 50)
        add_plat(70, 420, 140, 20)
        add_plat(590, 420, 140, 20)
        add_plat(220, 300, 120, 20, "moving_h", 240, 2.5, "x")
        add_plat(90, 180, 130, 20)
        add_plat(580, 180, 130, 20)
        data["coins"] = [
            pygame.Rect(130, 380, 20, 20),
            pygame.Rect(650, 380, 20, 20),
            pygame.Rect(145, 140, 20, 20),
            pygame.Rect(635, 140, 20, 20),
        ]
        data["powerups"].append([pygame.Rect(135, 515, 24, 24), "rapid"])
        data["powerups"].append([pygame.Rect(645, 515, 24, 24), "heart"])
        data["portal"] = pygame.Rect(378, 485, 45, 65)
        data["boss"] = {
            "name": "CYBER OVERLORD",
            "rect": pygame.Rect(350, 110, 100, 90),
            "hp": 30,
            "max_hp": 30,
            "vx": 4,
            "vy": 0,
            "state": "hover",
        "timer": 75,
        "flash": 0,
        "kind": "overlord"
    }
    return data
# --- GAME STATE & PLAYER INITIALIZATION ---
def reset_player(spawn_pos):
    return {
        "rect": pygame.Rect(spawn_pos[0], spawn_pos[1], 38, 42),
        "vx": 0,
        "vy": 0,
        "facing": 1,
        "on_ground": False,
        "jumps_left": 2,
        "dash_timer": 0,
        "dash_cd": 0,
        "shoot_cd": 0,
        "rapid_timer": 0,
        "speed_timer": 0,
        "invuln": 0,
        "hp": 3,
        "max_hp": 3,
    }


game_state = "TITLE"
current_level = 1
max_levels = 6
score = 0
high_score = 0
lives = 3
shake_timer = 0

lvl = load_level(current_level)
player = reset_player(lvl["spawn"])
bullets = []
particles = []
dash_ghosts = []


def hurt_player(knock_x=0):
    global lives, game_state, shake_timer, lvl, player
    if player["invuln"] > 0 or player["dash_timer"] > 0:
        return
    player["hp"] -= 1
    player["invuln"] = 75
    player["vy"] = -9
    player["vx"] = knock_x
    shake_timer = 12
    spawn_burst(particles, player["rect"].centerx, player["rect"].centery, RED, 16, 5)

    if player["hp"] <= 0:
        lives -= 1
        if lives <= 0:
            game_state = "GAMEOVER"
        else:
            lvl = load_level(current_level)
            player = reset_player(lvl["spawn"])
            bullets.clear()


def start_new_game():
    global current_level, score, lives, lvl, player, bullets, particles, game_state
    current_level = 1
    score = 0
    lives = 3
    lvl = load_level(current_level)
    player = reset_player(lvl["spawn"])
    bullets.clear()
    particles.clear()
    game_state = "PLAYING"


# --- MAIN GAME LOOP ---
while True:
    # 1. Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if game_state == "TITLE":
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    start_new_game()

            elif game_state in ("GAMEOVER", "VICTORY"):
                if event.key == pygame.K_r:
                    start_new_game()

            elif game_state == "PLAYING":
                if event.key in (pygame.K_p, pygame.K_ESCAPE):
                    game_state = "PAUSED"

                if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
                    if player["jumps_left"] > 0:
                        player["vy"] = -14.5
                        player["jumps_left"] -= 1
                        player["on_ground"] = False
                        puff_col = WHITE if player["jumps_left"] == 1 else CYAN
                        spawn_burst(particles, player["rect"].centerx, player["rect"].bottom, puff_col, 8, 3, 4)

                if event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT, pygame.K_k):
                    if player["dash_cd"] <= 0 and player["dash_timer"] <= 0:
                        player["dash_timer"] = 10
                        player["dash_cd"] = 45
                        player["vy"] = 0
                        spawn_burst(particles, player["rect"].centerx, player["rect"].centery, CYAN, 10, 4)

            elif game_state == "PAUSED":
                if event.key in (pygame.K_p, pygame.K_ESCAPE):
                    game_state = "PLAYING"
                elif event.key == pygame.K_r:
                    start_new_game()
    # 2. Update Game Logic
    if game_state == "PLAYING":
        keys = pygame.key.get_pressed()

        # Cooldowns & Timers
        if player["invuln"] > 0:
            player["invuln"] -= 1
        if player["dash_cd"] > 0:
            player["dash_cd"] -= 1
        if player["shoot_cd"] > 0:
            player["shoot_cd"] -= 1
        if player["rapid_timer"] > 0:
            player["rapid_timer"] -= 1
        if player["speed_timer"] > 0:
            player["speed_timer"] -= 1
        if shake_timer > 0:
            shake_timer -= 1

        # Shooting Blaster
        if (keys[pygame.K_f] or keys[pygame.K_j]) and player["shoot_cd"] <= 0:
            b_rect = pygame.Rect(
                player["rect"].centerx + (18 * player["facing"]) - 6,
                player["rect"].centery - 4,
                14,
                8,
            )
            bullets.append([b_rect, 11 * player["facing"], 0, "player"])
            player["shoot_cd"] = 8 if player["rapid_timer"] > 0 else 18

        # Horizontal Movement
        move_speed = 7.5 if player["speed_timer"] > 0 else 5.2
        if player["dash_timer"] > 0:
            player["dash_timer"] -= 1
            player["rect"].x += 14 * player["facing"]
            dash_ghosts.append([player["rect"].copy(), 10])
        else:
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                player["rect"].x -= move_speed
                player["facing"] = -1
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                player["rect"].x += move_speed
                player["facing"] = 1

            if abs(player["vx"]) > 0.2:
                player["rect"].x += player["vx"]
                player["vx"] *= 0.85
            else:
                player["vx"] = 0

        player["rect"].x = max(0, min(WIDTH - player["rect"].width, player["rect"].x))

        # Update Platforms (Moving & Crumbling)
        for i, (plat, ptype) in enumerate(lvl["platforms"]):
            meta = lvl["moving_meta"][i]
            meta["dx"], meta["dy"] = 0, 0

            if ptype == "moving_h":
                old_x = plat.x
                plat.x += meta["speed"] * meta["dir"]
                if abs(plat.x - meta["orig_x"]) >= meta["range"]:
                    meta["dir"] *= -1
                meta["dx"] = plat.x - old_x

            elif ptype == "moving_v":
                old_y = plat.y
                plat.y += meta["speed"] * meta["dir"]
                if abs(plat.y - meta["orig_y"]) >= meta["range"]:
                    meta["dir"] *= -1
                meta["dy"] = plat.y - old_y

            elif ptype == "crumble":
                if meta["timer"] > 0:
                    meta["timer"] -= 1
                    if meta["timer"] == 0 and not meta["broken"]:
                        meta["broken"] = True
                        meta["timer"] = 150
                        spawn_burst(particles, plat.centerx, plat.centery, CRUMBLE_BROWN, 10, 3)
                    elif meta["timer"] == 0 and meta["broken"]:
                        meta["broken"] = False

        # Gravity & Vertical Collisions
        if player["dash_timer"] <= 0:
            player["vy"] = min(16, player["vy"] + 0.75)
            player["rect"].y += player["vy"]

        player["on_ground"] = False
        for i, (plat, ptype) in enumerate(lvl["platforms"]):
            meta = lvl["moving_meta"][i]
            if ptype == "crumble" and meta["broken"]:
                continue

            if player["rect"].colliderect(plat) and player["vy"] >= 0:
                if player["rect"].bottom - player["vy"] <= plat.top + 14:
                    if ptype == "spring":
                        player["vy"] = -22
                        player["jumps_left"] = 2
                        spawn_burst(particles, plat.centerx, plat.top, SPRING_PINK, 12, 4)
                    else:
                        player["rect"].bottom = plat.top
                        player["vy"] = 0
                        player["on_ground"] = True
                        player["jumps_left"] = 2
                        player["rect"].x += meta["dx"]
                        player["rect"].y += meta["dy"]
                        if ptype == "crumble" and meta["timer"] == 0:
                            meta["timer"] = 35
        # Fall off bottom pit
        if player["rect"].top > HEIGHT + 40:
            hurt_player(0)

        # Hazards (Lava & Spikes)
        for haz_rect, htype in lvl["hazards"]:
            if player["rect"].colliderect(haz_rect):
                knock = -7 if player["rect"].centerx < haz_rect.centerx else 7
                hurt_player(knock)

        # Coins
        for coin in lvl["coins"][:]:
            if player["rect"].colliderect(coin):
                lvl["coins"].remove(coin)
                score += 100
                spawn_burst(particles, coin.centerx, coin.centery, GOLD, 10, 3, 4)

        # Power-Ups
        for p_item in lvl["powerups"][:]:
            prect, pkind = p_item
            if player["rect"].colliderect(prect):
                lvl["powerups"].remove(p_item)
                score += 150
                if pkind == "heart":
                    player["hp"] = min(player["max_hp"], player["hp"] + 1)
                    spawn_burst(particles, prect.centerx, prect.centery, HEART_RED, 12)
                elif pkind == "rapid":
                    player["rapid_timer"] = 480
                    spawn_burst(particles, prect.centerx, prect.centery, CYAN, 12)
                elif pkind == "speed":
                    player["speed_timer"] = 480
                    spawn_burst(particles, prect.centerx, prect.centery, GOLD, 12)

        # Regular Enemies
        for enemy in lvl["enemies"][:]:
            erect = enemy["rect"]
            erect.x += enemy["vx"]
            if erect.left <= enemy["min_x"] or erect.right >= enemy["max_x"]:
                enemy["vx"] *= -1
            if enemy["type"] == "flyer":
                erect.y = enemy["base_y"] + int(math.sin(pygame.time.get_ticks() * 0.006) * 28)

            if player["rect"].colliderect(erect):
                if player["vy"] > 0 and player["rect"].bottom - player["vy"] <= erect.top + 16:
                    enemy["hp"] -= 1
                    player["vy"] = -12
                    player["jumps_left"] = 2
                    spawn_burst(particles, erect.centerx, erect.top, PURPLE, 10)
                    if enemy["hp"] <= 0:
                        lvl["enemies"].remove(enemy)
                        score += 200
                else:
                    knock = -8 if player["rect"].centerx < erect.centerx else 8
                    hurt_player(knock)

        # --- BOSS AI & FIGHT MECHANICS ---
        boss = lvl["boss"]
        if boss:
            brect = boss["rect"]
            if boss["flash"] > 0:
                boss["flash"] -= 1

            # BOSS 1: STONE GOLEM (Level 3)
            if boss["kind"] == "golem":
                boss["timer"] -= 1
                if boss["state"] == "patrol":
                    brect.x += boss["vx"]
                    if brect.left <= 20 or brect.right >= WIDTH - 20:
                        boss["vx"] *= -1
                    if boss["timer"] <= 0:
                        boss["state"] = "jump_slam"
                        boss["vy"] = -17
                        boss["vx"] = 5 if player["rect"].centerx > brect.centerx else -5

                elif boss["state"] == "jump_slam":
                    boss["vy"] += 0.8
                    brect.x += boss["vx"]
                    brect.y += boss["vy"]
                    brect.x = max(20, min(WIDTH - brect.width - 20, brect.x))
                    if brect.bottom >= 550:
                        brect.bottom = 550
                        boss["vy"] = 0
                        boss["state"] = "patrol"
                        boss["timer"] = 100
                        boss["vx"] = -3.5 if brect.centerx > player["rect"].centerx else 3.5
                        shake_timer = 15
                        spawn_burst(particles, brect.centerx, brect.bottom, STONE_GRAY, 18, 6)
                        bullets.append([pygame.Rect(brect.left - 10, 525, 18, 22), -7, 0, "boss"])
                        bullets.append([pygame.Rect(brect.right, 525, 18, 22), 7, 0, "boss"])

            # BOSS 2: CYBER OVERLORD (Level 6)
            elif boss["kind"] == "overlord":
                enraged = boss["hp"] <= boss["max_hp"] // 2
                spd_mult = 1.45 if enraged else 1.0
                brect.x += boss["vx"] * spd_mult
                if brect.left <= 30 or brect.right >= WIDTH - 30:
                    boss["vx"] *= -1
                brect.y = 105 + int(math.sin(pygame.time.get_ticks() * 0.005) * 35)

                boss["timer"] -= 1
                if boss["timer"] <= 0:
                    boss["timer"] = 55 if enraged else 80
                    dx = player["rect"].centerx - brect.centerx
                    dy = player["rect"].centery - brect.centery
                    for spread in (-0.28, 0, 0.28):
                        ang = math.atan2(dy, dx) + spread
                        bullets.append([
                            pygame.Rect(brect.centerx - 7, brect.bottom, 14, 14),
                            math.cos(ang) * 6.5,
                            math.sin(ang) * 6.5,
                            "boss",
                        ])
                    if len(lvl["enemies"]) < 2 and random.random() < 0.35:
                        lvl["enemies"].append({
                            "rect": pygame.Rect(brect.centerx, 515, 34, 34),
                            "vx": random.choice([-3, 3]),
                            "min_x": 20,
                            "max_x": 780,
                            "type": "walker",
                            "hp": 1,
                        })
            # Player vs Boss Collision (Stomp or Contact)
            if player["rect"].colliderect(brect):
                if player["vy"] > 0 and player["rect"].bottom - player["vy"] <= brect.top + 22:
                    boss["hp"] -= 2
                    boss["flash"] = 8
                    player["vy"] = -14
                    player["jumps_left"] = 2
                    shake_timer = 8
                    spawn_burst(particles, brect.centerx, brect.top, GOLD, 14)
                else:
                    knock = -9 if player["rect"].centerx < brect.centerx else 9
                    hurt_player(knock)

            # Boss Defeated!
            if boss["hp"] <= 0:
                spawn_burst(particles, brect.centerx, brect.centery, GOLD, 45, 8, 7)
                spawn_burst(particles, brect.centerx, brect.centery, RED, 35, 7, 6)
                shake_timer = 25
                score += 1500
                lvl["boss"] = None

        # Projectiles Update
        for b in bullets[:]:
            brect, bvx, bvy, owner = b
            brect.x += bvx
            brect.y += bvy

            if brect.right < 0 or brect.left > WIDTH or brect.top > HEIGHT or brect.bottom < 0:
                bullets.remove(b)
                continue

            if owner == "player":
                hit = False
                for enemy in lvl["enemies"][:]:
                    if brect.colliderect(enemy["rect"]):
                        enemy["hp"] -= 1
                        hit = True
                        spawn_burst(particles, brect.centerx, brect.centery, CYAN, 8)
                        if enemy["hp"] <= 0:
                            lvl["enemies"].remove(enemy)
                            score += 200
                        break
                if not hit and lvl["boss"] and brect.colliderect(lvl["boss"]["rect"]):
                    lvl["boss"]["hp"] -= 1
                    lvl["boss"]["flash"] = 5
                    hit = True
                    spawn_burst(particles, brect.centerx, brect.centery, GOLD, 8)
                    if lvl["boss"]["hp"] <= 0:
                        b_box = lvl["boss"]["rect"]
                        spawn_burst(particles, b_box.centerx, b_box.centery, GOLD, 45, 8)
                        shake_timer = 25
                        score += 1500
                        lvl["boss"] = None
                if hit and b in bullets:
                    bullets.remove(b)

            elif owner == "boss":
                if brect.colliderect(player["rect"]):
                    bullets.remove(b)
                    knock = -7 if bvx < 0 else 7
                    hurt_player(knock)

        # Level Completion Portal Check
        portal_unlocked = (len(lvl["coins"]) == 0) and (lvl["boss"] is None)
        if portal_unlocked and player["rect"].colliderect(lvl["portal"]):
            score += 500
            if current_level < max_levels:
                current_level += 1
                lvl = load_level(current_level)
                player = reset_player(lvl["spawn"])
                bullets.clear()
                particles.clear()
            else:
                high_score = max(high_score, score)
                game_state = "VICTORY"

        # Update Particles & Dash Ghosts
        for p in particles[:]:
            p.update()
            if p.life <= 0:
                particles.remove(p)
        for g in dash_ghosts[:]:
            g[1] -= 1
            if g[1] <= 0:
                dash_ghosts.remove(g)
    # 3. Rendering
    ox = random.randint(-5, 5) if shake_timer > 0 else 0
    oy = random.randint(-5, 5) if shake_timer > 0 else 0

    if game_state == "TITLE":
        screen.fill(CYBER_VOID)
        title = font_lg.render("2D PLATFORMER: BOSS EDITION", True, GOLD)
        sub = font_md.render("6 Levels • 2 Boss Fights • Double Jump & Blaster", True, CYAN)
        ctrl = font_sm.render("Move: A/D or Arrows | Jump (x2): W/Space | Dash: Shift | Shoot: F", True, WHITE)
        prompt = font_md.render("Press ENTER or SPACE to Start", True, GREEN)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 160))
        screen.blit(sub, (WIDTH // 2 - sub.get_width() // 2, 235))
        screen.blit(ctrl, (WIDTH // 2 - ctrl.get_width() // 2, 310))
        screen.blit(prompt, (WIDTH // 2 - prompt.get_width() // 2, 410))

    else:
        screen.fill(lvl["bg"])

        # Draw Exit Portal
        portal_unlocked = (len(lvl["coins"]) == 0) and (lvl["boss"] is None)
        p_rect = lvl["portal"].move(ox, oy)
        p_col = CYAN if portal_unlocked else STONE_GRAY
        pygame.draw.rect(screen, p_col, p_rect, border_radius=12)
        pygame.draw.rect(screen, WHITE, p_rect, 3, border_radius=12)
        if not portal_unlocked:
            lock_txt = font_sm.render("LOCK", True, WHITE)
            screen.blit(lock_txt, (p_rect.x + 3, p_rect.centery - 8))

        # Draw Platforms
        for i, (plat, ptype) in enumerate(lvl["platforms"]):
            meta = lvl["moving_meta"][i]
            if ptype == "crumble" and meta["broken"]:
                pygame.draw.rect(screen, CRUMBLE_BROWN, plat.move(ox, oy), 2)
                continue
            r = plat.move(ox, oy)
            if ptype == "crumble" and meta["timer"] > 0:
                r.x += random.randint(-2, 2)
            col = {
                "solid": GREEN,
                "moving_h": MOVING_BLUE,
                "moving_v": MOVING_BLUE,
                "crumble": CRUMBLE_BROWN,
                "spring": SPRING_PINK,
            }.get(ptype, GREEN)
            pygame.draw.rect(screen, col, r)
            pygame.draw.rect(screen, BLACK, r, 2)

        # Draw Hazards
        for haz_rect, htype in lvl["hazards"]:
            r = haz_rect.move(ox, oy)
            if htype == "lava":
                pygame.draw.rect(screen, LAVA_ORANGE, r)
            elif htype == "spike":
                for sx in range(r.left, r.right - 10, 15):
                    pts = [(sx, r.bottom), (sx + 7, r.top), (sx + 15, r.bottom)]
                    pygame.draw.polygon(screen, SPIKE_SILVER, pts)

        # Draw Coins & Power-Ups
        for coin in lvl["coins"]:
            c = coin.move(ox, oy)
            pygame.draw.ellipse(screen, GOLD, c)
            pygame.draw.ellipse(screen, WHITE, c, 2)

        for prect, pkind in lvl["powerups"]:
            r = prect.move(ox, oy)
            pcol = {"heart": HEART_RED, "rapid": CYAN, "speed": GOLD}[pkind]
            pygame.draw.rect(screen, pcol, r, border_radius=6)
            pygame.draw.rect(screen, WHITE, r, 2, border_radius=6)

        # Draw Regular Enemies
        for enemy in lvl["enemies"]:
            er = enemy["rect"].move(ox, oy)
            ecol = PURPLE if enemy["type"] == "walker" else SUNSET_ORANGE
            pygame.draw.rect(screen, ecol, er, border_radius=5)
            pygame.draw.rect(screen, WHITE, er, 2, border_radius=5)

        # Draw Boss & Boss Health Bar
        if lvl["boss"]:
            boss = lvl["boss"]
            br = boss["rect"].move(ox, oy)
            bcol = WHITE if boss["flash"] > 0 else (STONE_GRAY if boss["kind"] == "golem" else PURPLE)
            pygame.draw.rect(screen, bcol, br, border_radius=8)
            pygame.draw.rect(screen, RED, br, 3, border_radius=8)
            pygame.draw.circle(screen, GOLD, (br.x + 28, br.y + 25), 8)
            pygame.draw.circle(screen, GOLD, (br.right - 28, br.y + 25), 8)

            bar_w = 360
            bar_x = WIDTH // 2 - bar_w // 2
            hp_ratio = max(0, boss["hp"] / boss["max_hp"])
            pygame.draw.rect(screen, BLACK, (bar_x - 3, 52, bar_w + 6, 22))
            pygame.draw.rect(screen, RED, (bar_x, 55, int(bar_w * hp_ratio), 16))
            b_label = font_sm.render(boss["name"], True, WHITE)
            screen.blit(b_label, (WIDTH // 2 - b_label.get_width() // 2, 32))

        # Draw Dash Ghosts, Player, Bullets & Particles
        for grect, _ in dash_ghosts:
            pygame.draw.rect(screen, CYAN, grect.move(ox, oy), 2)

        if player["invuln"] % 6 < 4:
            pr = player["rect"].move(ox, oy)
            pygame.draw.rect(screen, RED, pr, border_radius=5)
            pygame.draw.rect(screen, WHITE, pr, 2, border_radius=5)
            eye_x = pr.right - 12 if player["facing"] == 1 else pr.left + 6
            pygame.draw.rect(screen, WHITE, (eye_x, pr.y + 10, 6, 8))

        for brect, _, _, owner in bullets:
            bcol = CYAN if owner == "player" else LAVA_ORANGE
            pygame.draw.ellipse(screen, bcol, brect.move(ox, oy))

        for p in particles:
            p.draw(screen, ox, oy)

        # HUD & State Overlays
        for h in range(player["max_hp"]):
            hcol = HEART_RED if h < player["hp"] else STONE_GRAY
            pygame.draw.rect(screen, hcol, (18 + h * 26, 16, 20, 18), border_radius=4)

        hud_txt = font_sm.render(f"Lives: {lives}  |  Score: {score}  |  Coins Left: {len(lvl['coins'])}", True, WHITE)
        lvl_txt = font_sm.render(lvl["name"], True, GOLD)
        d_txt = font_sm.render("DASH READY" if player["dash_cd"] <= 0 else "DASH...", True, CYAN if player["dash_cd"] <= 0 else STONE_GRAY)
        screen.blit(hud_txt, (110, 17))
        screen.blit(lvl_txt, (WIDTH - lvl_txt.get_width() - 18, 17))
        screen.blit(d_txt, (18, 42))

        if game_state in ("PAUSED", "GAMEOVER", "VICTORY"):
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 175))
            screen.blit(overlay, (0, 0))
            msgs = {
                "PAUSED": ("PAUSED", WHITE, "Press P/ESC to Resume or R to Restart", CYAN),
                "GAMEOVER": ("GAME OVER", RED, f"Final Score: {score}  |  Press R to Retry", WHITE),
                "VICTORY": ("YOU DEFEATED THE OVERLORD!", GOLD, f"Final Score: {score} (Best: {high_score})  |  Press R to Play Again", CYAN),
            }
            m_title, c1, m_sub, c2 = msgs[game_state]
            t_surf = font_lg.render(m_title, True, c1)
            s_surf = font_md.render(m_sub, True, c2)
            screen.blit(t_surf, (WIDTH // 2 - t_surf.get_width() // 2, 230))
            screen.blit(s_surf, (WIDTH // 2 - s_surf.get_width() // 2, 305))

    pygame.display.flip()
    clock.tick(60)
