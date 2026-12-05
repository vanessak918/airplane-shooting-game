import pygame  # Install with: py -m pip install pygame-ce
import random
import math

pygame.init()

# -------------------- GAME WINDOW --------------------
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Airplane")
clock = pygame.time.Clock()

# -------------------- LOAD IMAGES --------------------
bg_img = pygame.image.load("bg_fit.png")
air_plane = pygame.image.load("plane.svg")
enemy_img = pygame.image.load("enemy.svg")
bullet_img = pygame.image.load("b.svg")

# Image dimensions
plane_w, plane_h = air_plane.get_size()
enemy_w, enemy_h = enemy_img.get_size()
bullet_w, bullet_h = bullet_img.get_size()

# -------------------- PLAYER AIRPLANE --------------------
player_speed = 5
px = width / 2 - plane_w / 2
py = height - plane_h - 10

# -------------------- ENEMY --------------------
ex = random.randint(0, width - enemy_w)
ey = random.randint(30, 180)
enemy_speed = 2
enemy_drop = 15

def show_enemy():
    """Draw the enemy and move it from side to side."""
    global ex, ey, enemy_speed

    screen.blit(enemy_img, (ex, ey))
    ex += enemy_speed

    # Reverse direction and move down when an edge is reached
    if ex <= 0:
        ex = 0
        enemy_speed = abs(enemy_speed)
        ey += enemy_drop
    elif ex >= width - enemy_w:
        ex = width - enemy_w
        enemy_speed = -abs(enemy_speed)
        ey += enemy_drop

    # If the enemy reaches the lower part, return it to the top
    if ey > height - enemy_h - plane_h:
        ey = random.randint(30, 180)
        ex = random.randint(0, width - enemy_w)

# -------------------- DISTANCE / BULLETS --------------------
def distance(ax, ay, bx, by):
    """Calculate the distance between two points."""
    x_dis = ax - bx
    y_dis = ay - by
    return math.sqrt(x_dis ** 2 + y_dis ** 2)

class Bullet:
    def __init__(self):
        self.img = bullet_img
        self.bx = px + plane_w / 2 - bullet_w / 2
        self.by = py
        self.b_speed = 10

    def hit(self):
        """Return True if this bullet hits the enemy."""
        global ex, ey, score

        # Exam collision points:
        # bullet: top row, middle column
        bullet_center_x = self.bx + bullet_w / 2
        bullet_center_y = self.by

        # enemy: bottom row, middle column
        enemy_center_x = ex + enemy_w / 2
        enemy_center_y = ey + enemy_h

        if distance(
            bullet_center_x, bullet_center_y,
            enemy_center_x, enemy_center_y
        ) < hit_threshold:
            score += 1
            print("Hit! Score:", score)

            # Place the enemy at a new random position
            ex = random.randint(0, width - enemy_w)
            ey = random.randint(30, 180)
            return True

        return False

bullets = []
bullet_speed = 10
hit_threshold = 40

def show_bullets():
    """Draw, move, and remove bullets safely."""
    for bullet in bullets[:]:
        screen.blit(bullet.img, (bullet.bx, bullet.by))
        bullet.by -= bullet.b_speed

        # Remove bullet after a hit or after leaving the screen
        if bullet.hit() or bullet.by + bullet_h < 0:
            bullets.remove(bullet)

# -------------------- SCORE --------------------
score = 0
font = pygame.font.Font(None, 32)
font_color = (255, 255, 255)

def show_score():
    text = "Score: " + str(score)
    score_render = font.render(text, True, font_color)
    screen.blit(score_render, (10, 10))

# -------------------- MAIN GAME LOOP --------------------
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Shoot when SPACE is pressed
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullets.append(Bullet())

    # Read currently held keys for smooth movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        px -= player_speed
    if keys[pygame.K_RIGHT]:
        px += player_speed
    if keys[pygame.K_UP]:
        py -= player_speed
    if keys[pygame.K_DOWN]:
        py += player_speed

    # Keep the airplane inside the window
    px = max(0, min(px, width - plane_w))
    py = max(0, min(py, height - plane_h))

    # Draw the background and game objects
    screen.blit(bg_img, (0, 0))
    screen.blit(air_plane, (px, py))
    show_enemy()
    show_bullets()
    show_score()

    pygame.display.flip()
    clock.tick(60)  # Limit game to 60 frames per second

pygame.quit()
