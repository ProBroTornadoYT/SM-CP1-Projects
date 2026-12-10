
"""
====================================================================
BSC 0.2 - HOW TO FIX "ModuleNotFoundError: No module named 'pygame'"
====================================================================
1. Open the VS Code Terminal (Press Ctrl + ` or Terminal -> New Terminal)
2. Run this command to install pygame (works on all Python versions):
       py -m pip install pygame-ce
   (If "py" doesn't work, try:  python -m pip install pygame-ce)
   (If you get an "externally-managed-environment" error, add --break-system-packages to the end)

3. If the Play button still gives an error, VS Code is using a different Python:
   - Click the Python version in the bottom-right corner of VS Code
   - Click "Enter interpreter path..." -> "Find..." and pick the Python where you installed pygame-ce
   - OR run the game directly in the terminal with:  py "BSC0.2_But_playable-ish.py"

AND THE BEST METHOD THAT ALWAYS WORK PASTE THIS IN THE TERMINAL WHEN YOU CLICK PLAY AND IT GIVE ERROR THEN JUST CLICK RUN AGAIN AND BOOM SIMPLE FIX ALWAYS WORKS
& "D:\asus data\Shree's Work\python.exe" "My stuff\BSC0.2_But_playable-ish.py"
====================================================================
"""


import pygame
import random
import math
import sys
from datetime import datetime

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 1280, 760
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BSC 0.2 - Definitive City Edition")
clock = pygame.time.Clock()

FONT_SM = pygame.font.SysFont("consolas", 16, bold=True)
FONT_MD = pygame.font.SysFont("consolas", 22, bold=True)
FONT_LG = pygame.font.SysFont("consolas", 34, bold=True)
FONT_XL = pygame.font.SysFont("impact", 58)

C_BG = (22, 26, 34)
C_ROAD = (42, 46, 56)
C_STRIPE = (235, 200, 75)
C_GRASS = (34, 85, 52)
C_SIDEWALK = (110, 115, 125)
C_PANEL = (18, 22, 30, 235)
C_ACCENT = (255, 195, 0)
C_RED = (230, 55, 65)
C_GREEN = (50, 210, 110)
C_BLUE = (65, 155, 255)
C_WHITE = (245, 247, 250)
C_GRAY = (140, 148, 160)

now = datetime.now()
if now.hour == 7 and now.minute == 0:
    MCD_MENU = {
        "burger": {"Vegi Double": 7.00, "Fry Potato Patty": 7.00, "Chef's Special Vegetarian": 7.00, "bread with cheese": 7.00},
        "Drink": {"Coke": 7.00, "Wine": 7.00, "Sprite": 7.00, "'I HATE PEP*I!' poster": 7.00},
        "burritoritos": {"Veg Burrito": 7.00, "Gravy Burrito": 7.00, "Saucy Burrito": 7.00, "Tortilla with cheese rolled": 7.00},
        "sides": {"Spicy Fries": 7.00, "waffle Fries": 7.00, "Simple Fries": 7.00, "BIG Fries": 7.00, "BIG Spicy Fries": 7.00, "BIG Waffle Fries": 7.00, "Potato Nuggets": 7.00, "Apple Slices": 7.00, "Ranch": 7.00, "Garlic-Butter Ranch": 7.00, "Tomato Sauce": 7.00}
    }
else:
    MCD_MENU = {
        "burger": {"Vegi Double": 6.67, "Fry Potato Patty": 5.23, "Chef's Special Vegetarian": 8.99, "bread with cheese": 2.00},
        "Drink": {"Coke": 1.00, "Wine": 10.00, "Sprite": 1.00, "'I HATE PEP*I!' poster": 5.00},
        "burritoritos": {"Veg Burrito": 2.99, "Gravy Burrito": 2.99, "Saucy Burrito": 2.99, "Tortilla with cheese rolled": 1.99},
        "sides": {"Spicy Fries": 1.99, "waffle Fries": 2.50, "Simple Fries": 1.99, "BIG Fries": 2.99, "BIG Spicy Fries": 2.99, "BIG Waffle Fries": 2.99, "Potato Nuggets": 2.99, "Apple Slices": 0.50, "Ranch": 0.69, "Garlic-Butter Ranch": 0.69, "Tomato Sauce": 0.69}
    }

GUN_SHOP_DATA = {
    "Pistol": {"price": 1500, "power": 0.20, "color": (160, 170, 180)},
    "Shotgun": {"price": 5000, "power": 0.35, "color": (139, 90, 43)},
    "AK-47": {"price": 15000, "power": 0.50, "color": (210, 140, 50)}
}

LOOT_VALUES = {"TV": 1500, "Jewelry": 4500, "Laptop": 2500, "Gold Watch": 6500, "Safe": 9000}

BUILDINGS = [
    {"id": "HOUSE", "name": "YOUR HOUSE (SAVE/SELL LOOT)", "rect": pygame.Rect(60, 110, 160, 110), "color": (85, 130, 190), "key": "0"},
    {"id": "GUN_SHOP", "name": "1: GUN SHOP", "rect": pygame.Rect(320, 110, 170, 110), "color": (165, 55, 55), "key": "1"},
    {"id": "MCDONALDS", "name": "2: MCDONALD'S", "rect": pygame.Rect(600, 110, 180, 110), "color": (220, 165, 25), "key": "2"},
    {"id": "BEG_SPOT", "name": "3: BEG ALLEY", "rect": pygame.Rect(890, 110, 160, 110), "color": (115, 105, 95), "key": "3"},
    {"id": "UNIVERSITY", "name": "4: UNIVERSITY & TITAN", "rect": pygame.Rect(60, 440, 190, 120), "color": (60, 115, 175), "key": "4"},
    {"id": "BANK", "name": "5/6: CITY BANK", "rect": pygame.Rect(350, 440, 180, 120), "color": (45, 155, 95), "key": "5"},
    {"id": "HOSPITAL", "name": "7: HOSPITAL", "rect": pygame.Rect(630, 440, 170, 120), "color": (225, 235, 245), "key": "7"},
    {"id": "CHOP_SHOP", "name": "8: STEAL CARS", "rect": pygame.Rect(890, 440, 160, 120), "color": (145, 75, 175), "key": "8"},
    {"id": "SUBURBS", "name": "9: ROB HOUSES", "rect": pygame.Rect(1090, 270, 150, 130), "color": (195, 115, 65), "key": "9"},
]

class Particle:
    def __init__(self, x, y, color, vx=None, vy=None, life=40, size=5):
        self.x = x
        self.y = y
        self.color = color
        self.vx = vx if vx is not None else random.uniform(-3.5, 3.5)
        self.vy = vy if vy is not None else random.uniform(-4.5, -1.0)
        self.life = life
        self.max_life = life
        self.size = size

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.12
        self.life -= 1

    def draw(self, surf):
        if self.life > 0:
            r = max(1, int(self.size * (self.life / self.max_life)))
            pygame.draw.circle(surf, self.color, (int(self.x), int(self.y)), r)

class FloatingText:
    def __init__(self, x, y, text, color=C_ACCENT):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.life = 75

    def update(self):
        self.y -= 0.9
        self.life -= 1

    def draw(self, surf):
        if self.life > 0:
            img = FONT_MD.render(self.text, True, self.color)
            surf.blit(img, (self.x - img.get_width() // 2, int(self.y)))

class TrafficCar:
    def __init__(self, lane_y, direction):
        self.y = lane_y
        self.dir = direction
        self.x = -80 if direction == 1 else WIDTH + 80
        self.speed = random.uniform(2.5, 5.2) * direction
        self.color = random.choice([(210, 60, 60), (60, 140, 220), (230, 200, 60), (220, 220, 230), (150, 70, 200)])
        self.rect = pygame.Rect(self.x, self.y, 54, 28)

    def update(self):
        self.x += self.speed
        self.rect.x = int(self.x)
        if self.dir == 1 and self.x > WIDTH + 100:
            self.x = -90
        elif self.dir == -1 and self.x < -100:
            self.x = WIDTH + 90

    def draw(self, surf):
        pygame.draw.rect(surf, self.color, self.rect, border_radius=6)
        windshield = pygame.Rect(self.rect.x + (32 if self.dir == 1 else 8), self.rect.y + 4, 14, 20)
        pygame.draw.rect(surf, (30, 40, 55), windshield, border_radius=3)
        headlight_x = self.rect.right - 3 if self.dir == 1 else self.rect.left
        pygame.draw.circle(surf, (255, 250, 180), (headlight_x, self.rect.y + 6), 3)
        pygame.draw.circle(surf, (255, 250, 180), (headlight_x, self.rect.bottom - 6), 3)
class CopCar:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.speed = 3.1
        self.rect = pygame.Rect(int(self.x), int(self.y), 52, 28)

    def update(self, target_x, target_y):
        dx = target_x - self.x
        dy = target_y - self.y
        dist = math.hypot(dx, dy)
        if dist > 1:
            self.x += (dx / dist) * self.speed
            self.y += (dy / dist) * self.speed
        self.rect.center = (int(self.x), int(self.y))

    def draw(self, surf, tick):
        pygame.draw.rect(surf, (20, 24, 34), self.rect, border_radius=6)
        pygame.draw.rect(surf, C_WHITE, (self.rect.x + 14, self.rect.y + 2, 24, 24))
        siren_color = C_RED if (tick // 8) % 2 == 0 else C_BLUE
        pygame.draw.circle(surf, siren_color, self.rect.center, 6)
        glow = pygame.Surface((48, 48), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*siren_color, 70), (24, 24), 22)
        surf.blit(glow, (self.rect.centerx - 24, self.rect.centery - 24))

class Game:
    def __init__(self):
        self.reset()

    def reset(self):
        self.items_inv = []
        self.guns_inv = []
        self.money = 0.0
        self.health = 100
        self.crime_stars = 0
        self.degree = False
        self.loan_debt = 0.0
        self.player_x = 140.0
        self.player_y = 260.0
        self.player_speed = 4.5
        self.walk_anim = 0.0
        self.state = "CITY"
        self.message = "Walk to any building or press 1-9 to fast-travel! Goal: $1,000,000 (Debt Free)"
        self.sub_msg = ""
        self.particles = []
        self.floating_texts = []
        self.traffic = [
            TrafficCar(295, 1),
            TrafficCar(345, -1),
            TrafficCar(605, 1),
            TrafficCar(655, -1),
        ]
        self.cops = []
        self.shake = 0
        self.day_time = 0.0
        self.mcd_order = []
        self.mcd_stage = "MENU"
        self.mcd_cat_idx = 0
        self.mcd_tip = 0
        self.patty_pos = 0.0
        self.patty_dir = 1
        self.uni_q = (12, 12)
        self.uni_input = ""
        self.wire_target = random.choice(["RED", "BLUE", "YELLOW"])
        self.jail_target = random.choice(["LEFT", "RIGHT", "UP"])
        self.game_over_reason = ""

    def spawn_burst(self, x, y, color, count=18):
        for _ in range(count):
            self.particles.append(Particle(x, y, color))

    def add_float(self, x, y, text, color=C_ACCENT):
        self.floating_texts.append(FloatingText(x, y, text, color))

    def sync_cops(self):
        while len(self.cops) < self.crime_stars:
            edge_x = random.choice([20, WIDTH - 20])
            edge_y = random.choice([80, HEIGHT - 80])
            self.cops.append(CopCar(edge_x, edge_y))
        while len(self.cops) > self.crime_stars:
            self.cops.pop()

    def enter_building(self, b_id):
        if b_id == "HOUSE":
            if self.items_inv:
                earned = sum(LOOT_VALUES.get(i, 500) for i in self.items_inv)
                self.money = round(self.money + earned, 2)
                self.items_inv.clear()
                self.spawn_burst(self.player_x, self.player_y, C_GREEN, 25)
                self.add_float(self.player_x, self.player_y - 20, f"+${earned:,.2f} STASH SOLD!", C_GREEN)
                self.message = f"Sold all stolen loot at your safehouse for ${earned:,.2f}!"
            else:
                self.message = "You're at your house. No stolen loot in inventory to fence."
        elif b_id == "GUN_SHOP":
            self.state = "GUN_SHOP"
        elif b_id == "MCDONALDS":
            self.state = "MCDONALDS"
            self.mcd_stage = "CHOOSE"
        elif b_id == "BEG_SPOT":
            self.do_beg()
        elif b_id == "UNIVERSITY":
            self.state = "UNIVERSITY"
            self.uni_q = (random.randint(11, 24), random.randint(11, 19))
            self.uni_input = ""
        elif b_id == "BANK":
            self.state = "BANK"
        elif b_id == "HOSPITAL":
            self.state = "HOSPITAL"
        elif b_id == "CHOP_SHOP":
            self.state = "STEAL_CARS"
            self.wire_target = random.choice(["RED", "BLUE", "YELLOW"])
        elif b_id == "SUBURBS":
            self.do_rob_house()

    def do_beg(self):
        outcome = random.choices(["generous", "cop", "nothing"], weights=[55, 25, 20])[0]
        if outcome == "generous":
            gain = random.randint(15, 50)
            self.money = round(self.money + gain, 2)
            self.add_float(self.player_x, self.player_y - 25, f"+${gain}", C_GREEN)
            self.message = "i am a woman but still you seem like a good man here is some moeny"
        elif outcome == "cop":
            self.crime_stars = min(6, self.crime_stars + 1)
            self.shake = 10
            self.message = "Crime star increased! BEGGING NOT ALLOWED POLICE FOUND YOU!"
        else:
            self.message = "lol no-one gave you anything apart from dust haha"

    def do_rob_house(self):
        if len(self.items_inv) >= 9:
            self.message = "Your 9-slot inventory is full! Go to Your House (0) to sell loot."
            return
        if random.random() < 0.58:
            item = random.choice(list(LOOT_VALUES.keys()))
            self.items_inv.append(item)
            self.crime_stars = min(6, self.crime_stars + 1)
            self.spawn_burst(self.player_x, self.player_y, C_ACCENT, 20)
            self.add_float(self.player_x, self.player_y - 25, f"STOLE {item}!", C_ACCENT)
            self.message = f"Stole {item} (Worth ${LOOT_VALUES[item]:,})! Return to House (0) to fence it."
        else:
            self.crime_stars = min(6, self.crime_stars + 2)
            self.health -= 15
            self.shake = 14
            self.spawn_burst(self.player_x, self.player_y, C_RED, 20)
            self.message = "Homeowner chased you out while laughing at you for being the worst thief ever!"
    def draw_button(self, surf, rect, text, bg=C_BLUE, fg=C_WHITE, border=None):
        mx, my = pygame.mouse.get_pos()
        hovered = rect.collidepoint(mx, my)
        color = tuple(min(255, c + 25) for c in bg) if hovered else bg
        pygame.draw.rect(surf, color, rect, border_radius=8)
        if border:
            pygame.draw.rect(surf, border, rect, 2, border_radius=8)
        txt = FONT_SM.render(text, True, fg)
        surf.blit(txt, (rect.centerx - txt.get_width() // 2, rect.centery - txt.get_height() // 2))
        return hovered

    def update_city(self, keys):
        moved = False
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.player_y -= self.player_speed
            moved = True
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.player_y += self.player_speed
            moved = True
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.player_x -= self.player_speed
            moved = True
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.player_x += self.player_speed
            moved = True

        self.player_x = max(25, min(WIDTH - 25, self.player_x))
        self.player_y = max(75, min(HEIGHT - 75, self.player_y))

        if moved:
            self.walk_anim += 0.25
            if random.random() < 0.25:
                self.particles.append(Particle(self.player_x, self.player_y + 14, (130, 130, 130), random.uniform(-0.8, 0.8), -0.5, 18, 3))

        p_rect = pygame.Rect(int(self.player_x) - 12, int(self.player_y) - 12, 24, 24)
        for car in self.traffic:
            car.update()
            if p_rect.colliderect(car.rect):
                self.health -= 1
                self.shake = 6
                self.player_y += 18 if self.player_y > car.rect.centery else -18
                self.message = "Watch out for traffic! Lost health."

        self.sync_cops()
        for cop in self.cops:
            cop.update(self.player_x, self.player_y)
            if p_rect.colliderect(cop.rect):
                self.state = "POLICE"
                self.shake = 12
                break

        if self.loan_debt > 0 and random.random() < 0.002:
            self.loan_debt = round(self.loan_debt * 1.01, 2)

        if self.money >= 1000000 and self.loan_debt == 0:
            self.state = "WIN"
        elif self.health <= 0:
            self.game_over_reason = "GAME OVER! You died."
            self.state = "LOSE"

    def draw_city(self, surf, tick):
        surf.fill(C_GRASS)
        pygame.draw.rect(surf, C_SIDEWALK, (0, 270, WIDTH, 115))
        pygame.draw.rect(surf, C_ROAD, (0, 282, WIDTH, 90))
        pygame.draw.rect(surf, C_SIDEWALK, (0, 580, WIDTH, 115))
        pygame.draw.rect(surf, C_ROAD, (0, 592, WIDTH, 90))

        for x in range(0, WIDTH, 60):
            pygame.draw.rect(surf, C_STRIPE, (x + (tick * 2) % 60 - 30, 325, 30, 4))
            pygame.draw.rect(surf, C_STRIPE, (x - (tick * 2) % 60 + 30, 635, 30, 4))

        p_rect = pygame.Rect(int(self.player_x) - 14, int(self.player_y) - 14, 28, 28)
        for b in BUILDINGS:
            r = b["rect"]
            pygame.draw.rect(surf, (15, 18, 24), r.move(6, 6), border_radius=10)
            pygame.draw.rect(surf, b["color"], r, border_radius=10)
            pygame.draw.rect(surf, C_WHITE, r, 2, border_radius=10)
            door = pygame.Rect(r.centerx - 16, r.bottom - 14, 32, 14)
            pygame.draw.rect(surf, (35, 30, 25), door)
            lbl = FONT_SM.render(b["name"], True, C_WHITE if b["id"] != "HOSPITAL" else (20, 25, 35))
            surf.blit(lbl, (r.centerx - lbl.get_width() // 2, r.centery - lbl.get_height() // 2))
            if p_rect.colliderect(r.inflate(16, 16)):
                prompt = FONT_SM.render("[E] ENTER", True, C_ACCENT)
                surf.blit(prompt, (r.centerx - prompt.get_width() // 2, r.top - 22))

        for car in self.traffic:
            car.draw(surf)
        for cop in self.cops:
            cop.draw(surf, tick)

        bob = math.sin(self.walk_anim) * 3
        px, py = int(self.player_x), int(self.player_y + bob)
        pygame.draw.circle(surf, (20, 20, 20), (px, int(self.player_y) + 14), 10)
        pygame.draw.circle(surf, (255, 210, 170), (px, py - 6), 9)
        pygame.draw.rect(surf, (40, 180, 255), (px - 8, py + 2, 16, 14), border_radius=4)
        if self.guns_inv:
            pygame.draw.rect(surf, (50, 55, 65), (px + 6, py + 4, 12, 4))

        self.day_time = (self.day_time + 0.0008) % (math.pi * 2)
        darkness = int(max(0, math.sin(self.day_time)) * 115)
        if darkness > 0:
            night = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            night.fill((10, 15, 35, darkness))
            pygame.draw.circle(night, (0, 0, 0, 0), (px, py), 110)
            surf.blit(night, (0, 0))

    def draw_modal_bg(self, surf, title, accent=C_ACCENT):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((10, 14, 22, 200))
        surf.blit(overlay, (0, 0))
        box = pygame.Rect(190, 90, 900, 560)
        pygame.draw.rect(surf, (24, 29, 40), box, border_radius=14)
        pygame.draw.rect(surf, accent, box, 3, border_radius=14)
        t_img = FONT_LG.render(title, True, accent)
        surf.blit(t_img, (box.centerx - t_img.get_width() // 2, box.y + 22))
        return box
    def handle_click(self, pos):
        if self.state == "GUN_SHOP":
            y = 190
            for g_name, data in GUN_SHOP_DATA.items():
                buy_r = pygame.Rect(250, y, 360, 48)
                if buy_r.collidepoint(pos):
                    if self.money >= data["price"] and len(self.guns_inv) < 3:
                        self.money = round(self.money - data["price"], 2)
                        self.guns_inv.append(g_name)
                        self.spawn_burst(WIDTH // 2, HEIGHT // 2, C_ACCENT, 20)
                        self.message = f"Gun bought: {g_name}!"
                    else:
                        self.message = "Not enough money or gun slots full"
                y += 65
            for idx, g_name in enumerate(list(self.guns_inv)):
                sell_r = pygame.Rect(670, 190 + idx * 65, 360, 48)
                if sell_r.collidepoint(pos):
                    self.guns_inv.pop(idx)
                    self.money = round(self.money + GUN_SHOP_DATA[g_name]["price"] * 0.5, 2)
                    self.message = f"Gun sold: {g_name}"
            if pygame.Rect(540, 570, 200, 46).collidepoint(pos):
                self.state = "CITY"

        elif self.state == "MCDONALDS":
            if self.mcd_stage == "CHOOSE":
                if pygame.Rect(260, 240, 230, 60).collidepoint(pos):
                    self.mcd_stage = "WORK"
                    self.patty_pos = 0.0
                elif pygame.Rect(525, 240, 230, 60).collidepoint(pos):
                    self.mcd_stage = "MENU"
                    self.mcd_order = []
                elif pygame.Rect(790, 240, 230, 60).collidepoint(pos):
                    self.state = "CITY"
            elif self.mcd_stage == "WORK":
                if pygame.Rect(440, 430, 400, 60).collidepoint(pos):
                    if 0.38 <= self.patty_pos <= 0.62:
                        self.money = round(self.money + 140, 2)
                        self.spawn_burst(WIDTH // 2, 340, C_GREEN, 25)
                        self.message = "Good job! Earned $140 flipping patties."
                    else:
                        self.shake = 12
                        self.message = "Bad patties! You got fired from McDonald's."
                    self.state = "CITY"
            elif self.mcd_stage == "MENU":
                cats = list(MCD_MENU.keys())
                for i, c in enumerate(cats):
                    if pygame.Rect(220 + i * 210, 155, 195, 36).collidepoint(pos):
                        self.mcd_cat_idx = i
                cur_cat = cats[self.mcd_cat_idx]
                for idx, (item, price) in enumerate(MCD_MENU[cur_cat].items()):
                    r = pygame.Rect(230 + (idx % 2) * 420, 210 + (idx // 2) * 44, 400, 36)
                    if r.collidepoint(pos) and len(self.mcd_order) < 8:
                        self.mcd_order.append((item, price))
                if pygame.Rect(230, 570, 180, 46).collidepoint(pos):
                    self.mcd_order.clear()
                if pygame.Rect(440, 570, 220, 46).collidepoint(pos) and self.mcd_order:
                    sub = sum(p for _, p in self.mcd_order)
                    tot = round(sub * 1.04 + self.mcd_tip, 2)
                    if self.money >= tot:
                        self.money = round(self.money - tot, 2)
                        self.health = min(100, self.health + len(self.mcd_order) * 9)
                        self.spawn_burst(WIDTH // 2, HEIGHT // 2, C_GREEN, 25)
                        self.message = f"ORDER PLACED! Paid ${tot:.2f} & restored health!"
                    else:
                        self.message = "Gng u broke ngl"
                    self.state = "CITY"
                if pygame.Rect(690, 570, 170, 46).collidepoint(pos):
                    self.mcd_tip += 1
                if pygame.Rect(880, 570, 170, 46).collidepoint(pos):
                    self.state = "CITY"

        elif self.state == "UNIVERSITY":
            if pygame.Rect(250, 460, 240, 55).collidepoint(pos):
                if self.uni_input == str(self.uni_q[0] * self.uni_q[1]):
                    self.degree = True
                    self.spawn_burst(WIDTH // 2, HEIGHT // 2, C_BLUE, 25)
                    self.message = "Good grades! You graduated! Titan InfoTech is now unlocked."
                    self.state = "CITY"
                else:
                    self.message = "Bad grades! You failed."
                    self.state = "CITY"
            elif pygame.Rect(520, 460, 280, 55).collidepoint(pos):
                if self.degree:
                    self.state = "TITAN"
                else:
                    self.message = "You need good grades and a degree first!"
            elif pygame.Rect(830, 460, 200, 55).collidepoint(pos):
                self.state = "CITY"

        elif self.state == "TITAN":
            if pygame.Rect(250, 280, 250, 65).collidepoint(pos):
                if random.random() < 0.78:
                    self.money = round(self.money + 22000, 2)
                    self.spawn_burst(WIDTH // 2, HEIGHT // 2, C_GREEN, 25)
                    self.message = "Shift complete! You got paid $22,000."
                else:
                    self.degree = False
                    self.message = "You messed up the code and got fired!"
                self.state = "CITY"
            elif pygame.Rect(525, 280, 250, 65).collidepoint(pos):
                if random.random() < 0.82:
                    self.money = round(self.money + 38000, 2)
                    self.health -= 20
                    self.message = "Overtime complete! Earned $38,000, lost 20 health."
                else:
                    self.health -= 25
                    self.degree = False
                    self.message = "You messed up the code and got fired!"
                self.state = "CITY"
            elif pygame.Rect(800, 280, 230, 65).collidepoint(pos):
                self.state = "CITY"

        elif self.state == "BANK":
            if pygame.Rect(240, 250, 380, 58).collidepoint(pos):
                if self.loan_debt == 0:
                    self.money = round(self.money + 15000, 2)
                    self.loan_debt = 18000.0
                    self.message = "Loan approved! +$15,000 ($18,000 debt)."
                else:
                    self.message = "Pay off your current loan first."
                self.state = "CITY"
            elif pygame.Rect(660, 250, 380, 58).collidepoint(pos):
                if self.loan_debt > 0 and self.money >= self.loan_debt:
                    self.money = round(self.money - self.loan_debt, 2)
                    self.loan_debt = 0.0
                    self.message = "Loan paid off!"
                else:
                    self.message = "bro is broke lol"
                self.state = "CITY"
            elif pygame.Rect(240, 340, 800, 65).collidepoint(pos):
                if self.guns_inv:
                    bonus = sum(GUN_SHOP_DATA[g]["power"] for g in self.guns_inv)
                    if random.random() < min(0.75, 0.25 + bonus):
                        haul = random.randint(200000, 340000)
                        self.money = round(self.money + haul, 2)
                        self.crime_stars = min(6, self.crime_stars + 4)
                        self.spawn_burst(WIDTH // 2, HEIGHT // 2, C_ACCENT, 40)
                        self.message = f"Heist successful (+${haul:,})! Police are hunting you!"
                    else:
                        self.crime_stars = min(6, self.crime_stars + 5)
                        self.health -= 35
                        self.shake = 18
                        self.message = "Guards shot back! You escaped empty-handed."
                else:
                    self.crime_stars = min(6, self.crime_stars + 2)
                    self.message = "You have no guns! The guards laughed, called you a loser and called the cops."
                self.state = "CITY"
            elif pygame.Rect(540, 560, 200, 48).collidepoint(pos):
                self.state = "CITY"

        elif self.state == "HOSPITAL":
            if pygame.Rect(340, 300, 600, 65).collidepoint(pos):
                if self.money >= 350:
                    self.money = round(self.money - 350, 2)
                    self.health = 100
                    self.spawn_burst(WIDTH // 2, HEIGHT // 2, C_GREEN, 25)
                    self.message = "Full Health!"
                else:
                    self.message = "Broke-er than ever FAHHH!"
                self.state = "CITY"
            elif pygame.Rect(540, 560, 200, 48).collidepoint(pos):
                self.state = "CITY"

        elif self.state == "STEAL_CARS":
            colors = [("RED", C_RED), ("BLUE", C_BLUE), ("YELLOW", C_ACCENT)]
            for idx, (w_name, _) in enumerate(colors):
                if pygame.Rect(260 + idx * 265, 310, 230, 65).collidepoint(pos):
                    if w_name == self.wire_target:
                        val = random.randint(8000, 20000)
                        self.money = round(self.money + val, 2)
                        self.crime_stars = min(6, self.crime_stars + 2)
                        self.spawn_burst(WIDTH // 2, HEIGHT // 2, C_ACCENT, 25)
                        self.message = f"Car stolen and sold for ${val:,}! Crime stars increased."
                    else:
                        self.crime_stars = min(6, self.crime_stars + 1)
                        self.shake = 12
                        self.message = "Car alarm went off! Cops are after you."
                    self.state = "CITY"

        elif self.state == "POLICE":
            if pygame.Rect(240, 310, 250, 65).collidepoint(pos):
                if self.guns_inv:
                    power = min(0.80, 0.35 + sum(GUN_SHOP_DATA[g]["power"] for g in self.guns_inv))
                    if random.random() < power:
                        self.crime_stars = min(6, self.crime_stars + 1)
                        self.health -= 18
                        self.cops.clear()
                        self.player_x, self.player_y = 140.0, 260.0
                        self.message = "You fought off the cops, but wanted level went up!"
                        self.state = "CITY"
                    else:
                        self.health -= 40
                        self.enter_jail()
                else:
                    self.message = "No guns to shoot with! You got busted."
                    self.enter_jail()
            elif pygame.Rect(515, 310, 250, 65).collidepoint(pos):
                if random.random() < max(0.25, 0.72 - self.crime_stars * 0.08):
                    self.crime_stars = max(0, self.crime_stars - 1)
                    self.cops.clear()
                    self.player_x, self.player_y = 140.0, 260.0
                    self.message = "You lost the cops!"
                    self.state = "CITY"
                else:
                    self.message = "Caught while running!"
                    self.enter_jail()
            elif pygame.Rect(790, 310, 250, 65).collidepoint(pos):
                self.enter_jail()

        elif self.state == "JAIL":
            if pygame.Rect(260, 270, 760, 58).collidepoint(pos):
                self.money = round(max(0.0, self.money - 2500), 2)
                self.message = "You paid bail/served time and returned home."
                self.state = "CITY"
            dirs = ["LEFT", "RIGHT", "UP"]
            for idx, d in enumerate(dirs):
                if pygame.Rect(260 + idx * 265, 370, 230, 58).collidepoint(pos):
                    if d == self.jail_target:
                        self.crime_stars = 3
                        self.message = "JAILBREAK! You escaped, but cops are hunting you again!"
                        self.state = "CITY"
                    else:
                        self.health -= 20
                        self.shake = 14
                        self.jail_target = random.choice(["LEFT", "RIGHT", "UP"])
                        self.message = "Escape failed! Guards beat you up and extended your sentence."
                        if self.health <= 0:
                            self.game_over_reason = "GAME OVER! You died in prison."
                            self.state = "LOSE"

        elif self.state in ("WIN", "LOSE"):
            if pygame.Rect(490, 440, 300, 65).collidepoint(pos):
                self.reset()

    def enter_jail(self):
        self.crime_stars = 0
        self.guns_inv.clear()
        self.items_inv.clear()
        self.cops.clear()
        self.player_x, self.player_y = 140.0, 260.0
        self.jail_target = random.choice(["LEFT", "RIGHT", "UP"])
        if self.health <= 0:
            self.game_over_reason = "GAME OVER! You died."
            self.state = "LOSE"
        else:
            self.state = "JAIL"

    def draw_ui(self, surf):
        if self.state == "GUN_SHOP":
            self.draw_modal_bg(surf, "GUN STORE!", C_RED)
            y = 190
            for g_name, data in GUN_SHOP_DATA.items():
                self.draw_button(surf, pygame.Rect(250, y, 360, 48), f"BUY {g_name} - ${data['price']:,}", (60, 70, 85), C_WHITE, C_ACCENT)
                y += 65
            for idx, g_name in enumerate(self.guns_inv):
                sell_v = int(GUN_SHOP_DATA[g_name]["price"] * 0.5)
                self.draw_button(surf, pygame.Rect(670, 190 + idx * 65, 360, 48), f"SELL [{idx}] {g_name} (+${sell_v:,})", (120, 50, 55))
            self.draw_button(surf, pygame.Rect(540, 570, 200, 46), "LEAVE", C_GRAY, (15, 15, 20))

        elif self.state == "MCDONALDS":
            self.draw_modal_bg(surf, "MCDONALD'S", C_ACCENT)
            if self.mcd_stage == "CHOOSE":
                self.draw_button(surf, pygame.Rect(260, 240, 230, 60), "1: GET JOB (FLIP)", C_GREEN, (15, 20, 15))
                self.draw_button(surf, pygame.Rect(525, 240, 230, 60), "2: EAT HERE", C_ACCENT, (15, 20, 15))
                self.draw_button(surf, pygame.Rect(790, 240, 230, 60), "3: LEAVE", C_GRAY, (15, 20, 15))
            elif self.mcd_stage == "WORK":
                self.patty_pos += 0.018 * self.patty_dir
                if self.patty_pos >= 1.0 or self.patty_pos <= 0.0:
                    self.patty_dir *= -1
                bar = pygame.Rect(340, 320, 600, 40)
                pygame.draw.rect(surf, (50, 55, 65), bar, border_radius=8)
                pygame.draw.rect(surf, C_GREEN, (340 + int(600 * 0.38), 320, int(600 * 0.24), 40))
                marker_x = 340 + int(600 * self.patty_pos)
                pygame.draw.rect(surf, C_WHITE, (marker_x - 4, 312, 8, 56))
                self.draw_button(surf, pygame.Rect(440, 430, 400, 60), "CLICK TO FLIP PATTY IN GREEN ZONE!", C_ACCENT, (15, 15, 20))
            elif self.mcd_stage == "MENU":
                cats = list(MCD_MENU.keys())
                for i, c in enumerate(cats):
                    bg = C_ACCENT if i == self.mcd_cat_idx else (55, 62, 75)
                    fg = (15, 15, 20) if i == self.mcd_cat_idx else C_WHITE
                    self.draw_button(surf, pygame.Rect(220 + i * 210, 155, 195, 36), c.upper(), bg, fg)
                cur_cat = cats[self.mcd_cat_idx]
                for idx, (item, price) in enumerate(MCD_MENU[cur_cat].items()):
                    r = pygame.Rect(230 + (idx % 2) * 420, 210 + (idx // 2) * 44, 400, 36)
                    self.draw_button(surf, r, f"{item} - ${price:.2f}", (45, 52, 66))
                sub = sum(p for _, p in self.mcd_order)
                tot = round(sub * 1.04 + self.mcd_tip, 2)
                summary = FONT_SM.render(f"Order ({len(self.mcd_order)} items) | Tax 4% | Tip: ${self.mcd_tip} | Total: ${tot:.2f}", True, C_ACCENT)
                surf.blit(summary, (230, 530))
                self.draw_button(surf, pygame.Rect(230, 570, 180, 46), "CLEAR", C_RED)
                self.draw_button(surf, pygame.Rect(440, 570, 220, 46), "CONFIRM & PAY", C_GREEN, (15, 20, 15))
                self.draw_button(surf, pygame.Rect(690, 570, 170, 46), "+$1 TIP", C_BLUE)
                self.draw_button(surf, pygame.Rect(880, 570, 170, 46), "LEAVE", C_GRAY, (15, 20, 15))

        elif self.state == "UNIVERSITY":
            self.draw_modal_bg(surf, "UNIVERSITY & TITAN GATEWAY", C_BLUE)
            q_txt = FONT_LG.render(f"EXAM: What is {self.uni_q[0]} x {self.uni_q[1]}?", True, C_WHITE)
            surf.blit(q_txt, (WIDTH // 2 - q_txt.get_width() // 2, 230))
            in_box = pygame.Rect(490, 300, 300, 55)
            pygame.draw.rect(surf, (15, 18, 25), in_box, border_radius=8)
            pygame.draw.rect(surf, C_ACCENT, in_box, 2, border_radius=8)
            ans_img = FONT_LG.render(self.uni_input + "_", True, C_ACCENT)
            surf.blit(ans_img, (in_box.centerx - ans_img.get_width() // 2, in_box.y + 10))
            self.draw_button(surf, pygame.Rect(250, 460, 240, 55), "SUBMIT EXAM", C_GREEN, (15, 20, 15))
            self.draw_button(surf, pygame.Rect(520, 460, 280, 55), "TITAN INFOTECH", C_BLUE if self.degree else (60, 65, 75))
            self.draw_button(surf, pygame.Rect(830, 460, 200, 55), "LEAVE", C_GRAY, (15, 20, 15))

        elif self.state == "TITAN":
            self.draw_modal_bg(surf, "TITAN INFOTECH HQ", C_BLUE)
            self.draw_button(surf, pygame.Rect(250, 280, 250, 65), "REGULAR SHIFT (+$22k)", C_GREEN, (15, 20, 15))
            self.draw_button(surf, pygame.Rect(525, 280, 250, 65), "OVERTIME (+$38k / -20HP)", C_ACCENT, (15, 20, 15))
            self.draw_button(surf, pygame.Rect(800, 280, 230, 65), "LEAVE", C_GRAY, (15, 20, 15))

        elif self.state == "BANK":
            self.draw_modal_bg(surf, "THE BANK! CHA-CHING", C_GREEN)
            self.draw_button(surf, pygame.Rect(240, 250, 380, 58), "GET LOAN (+$15,000)", C_BLUE)
            self.draw_button(surf, pygame.Rect(660, 250, 380, 58), f"PAY LOAN (${self.loan_debt:,.2f})", C_GREEN, (15, 20, 15))
            self.draw_button(surf, pygame.Rect(240, 340, 800, 65), "STEAL BANK! (HEIST)", C_RED)
            self.draw_button(surf, pygame.Rect(540, 560, 200, 48), "LEAVE", C_GRAY, (15, 20, 15))

        elif self.state == "HOSPITAL":
            self.draw_modal_bg(surf, "CITY HOSPITAL", C_WHITE)
            self.draw_button(surf, pygame.Rect(340, 300, 600, 65), "HEAL TO 100 HEALTH ($350)", C_GREEN, (15, 20, 15))
            self.draw_button(surf, pygame.Rect(540, 560, 200, 48), "LEAVE", C_GRAY, (15, 20, 15))

        elif self.state == "STEAL_CARS":
            self.draw_modal_bg(surf, "HOTWIRE CAR - CUT A WIRE", C_ACCENT)
            for idx, (w_name, col) in enumerate([("RED", C_RED), ("BLUE", C_BLUE), ("YELLOW", C_ACCENT)]):
                self.draw_button(surf, pygame.Rect(260 + idx * 265, 310, 230, 65), f"CUT {w_name} WIRE", col, (15, 15, 20) if w_name == "YELLOW" else C_WHITE)

        elif self.state == "POLICE":
            self.draw_modal_bg(surf, f"POLICE HUNTING YOU! ({self.crime_stars}/6 STARS)", C_RED)
            self.draw_button(surf, pygame.Rect(240, 310, 250, 65), "1: SHOOT POLICEMEN", C_RED)
            self.draw_button(surf, pygame.Rect(515, 310, 250, 65), "2: RUN AWAY", C_ACCENT, (15, 15, 20))
            self.draw_button(surf, pygame.Rect(790, 310, 250, 65), "3: SURRENDER", C_GRAY, (15, 15, 20))

        elif self.state == "JAIL":
            self.draw_modal_bg(surf, "YOU ARE BUSTED AND IN JAIL!", C_RED)
            self.draw_button(surf, pygame.Rect(260, 270, 760, 58), "1: SERVE TIME / PAY BAIL (-$2,500)", C_BLUE)
            for idx, d in enumerate(["LEFT", "RIGHT", "UP"]):
                self.draw_button(surf, pygame.Rect(260 + idx * 265, 370, 230, 58), f"2: PICK LOCK {d}", C_ACCENT, (15, 15, 20))

        elif self.state in ("WIN", "LOSE"):
            col = C_GREEN if self.state == "WIN" else C_RED
            self.draw_modal_bg(surf, "YOU WIN! EARNED $1,000,000!" if self.state == "WIN" else self.game_over_reason, col)
            self.draw_button(surf, pygame.Rect(490, 440, 300, 65), "PLAY AGAIN", col, (15, 15, 20))

    def draw_hud(self, surf):
        pygame.draw.rect(surf, (15, 18, 26), (0, 0, WIDTH, 60))
        pygame.draw.line(surf, C_ACCENT, (0, 60), (WIDTH, 60), 2)
        pygame.draw.rect(surf, (60, 25, 30), (20, 16, 200, 26), border_radius=6)
        pygame.draw.rect(surf, C_GREEN if self.health > 35 else C_RED, (20, 16, int(200 * max(0, self.health) / 100), 26), border_radius=6)
        surf.blit(FONT_SM.render(f"HP: {self.health}/100", True, C_WHITE), (75, 21))

        stars_txt = "★" * self.crime_stars + "☆" * (6 - self.crime_stars)
        surf.blit(FONT_MD.render(f"WANTED: {stars_txt}", True, C_RED if self.crime_stars > 0 else C_GRAY), (245, 18))
        surf.blit(FONT_MD.render(f"MONEY: ${self.money:,.2f} / $1,000,000", True, C_GREEN), (535, 18))
        surf.blit(FONT_SM.render(f"GUNS({len(self.guns_inv)}/3): {', '.join(self.guns_inv) or 'None'} | LOOT({len(self.items_inv)}/9)", True, C_ACCENT), (920, 21))

        pygame.draw.rect(surf, (15, 18, 26), (0, HEIGHT - 52, WIDTH, 52))
        pygame.draw.line(surf, C_ACCENT, (0, HEIGHT - 52), (WIDTH, HEIGHT - 52), 2)
        surf.blit(FONT_SM.render(f"> {self.message}", True, C_WHITE), (20, HEIGHT - 34))

def main():
    game = Game()
    tick = 0
    while True:
        tick += 1
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                game.handle_click(event.pos)
            elif event.type == pygame.KEYDOWN:
                if game.state == "CITY":
                    if event.key == pygame.K_e:
                        p_rect = pygame.Rect(int(game.player_x) - 14, int(game.player_y) - 14, 28, 28)
                        for b in BUILDINGS:
                            if p_rect.colliderect(b["rect"].inflate(16, 16)):
                                game.enter_building(b["id"])
                    elif event.unicode in "012345789":
                        for b in BUILDINGS:
                            if b["key"] == event.unicode:
                                game.player_x, game.player_y = float(b["rect"].centerx), float(b["rect"].bottom + 18)
                                game.enter_building(b["id"])
                    elif event.unicode == "6":
                        for b in BUILDINGS:
                            if b["id"] == "BANK":
                                game.player_x, game.player_y = float(b["rect"].centerx), float(b["rect"].bottom + 18)
                                game.state = "BANK"
                elif game.state == "UNIVERSITY":
                    if event.key == pygame.K_BACKSPACE:
                        game.uni_input = game.uni_input[:-1]
                    elif event.unicode.isdigit() and len(game.uni_input) < 5:
                        game.uni_input += event.unicode

        if game.state == "CITY":
            game.update_city(keys)

        canvas = pygame.Surface((WIDTH, HEIGHT))
        game.draw_city(canvas, tick)

        for p in list(game.particles):
            p.update()
            p.draw(canvas)
            if p.life <= 0:
                game.particles.remove(p)

        for ft in list(game.floating_texts):
            ft.update()
            ft.draw(canvas)
            if ft.life <= 0:
                game.floating_texts.remove(ft)

        if game.state != "CITY":
            game.draw_ui(canvas)

        game.draw_hud(canvas)

        ox = random.randint(-game.shake, game.shake) if game.shake > 0 else 0
        oy = random.randint(-game.shake, game.shake) if game.shake > 0 else 0
        if game.shake > 0:
            game.shake -= 1

        screen.fill((0, 0, 0))
        screen.blit(canvas, (ox, oy))
        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()
