import pygame
import random
import sys

# Inicialización
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Tom y Jerry - Recolección de Quesos")
clock = pygame.time.Clock()

# 🎨 Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (50, 50, 50)
YELLOW = (255, 215, 0)
RED = (200, 0, 0)

# 📸 Fondo
try:
    background = pygame.image.load("Fondo.jpg")
    background = pygame.transform.scale(background, (800, 600))
except:
    background = None

# 🐭 Jerry (jugador)
jerry_size = 60
try:
    jerry_img = pygame.image.load("Jerry.png").convert_alpha()
    jerry_img = pygame.transform.scale(jerry_img, (jerry_size, jerry_size))
except:
    jerry_img = None

jerry_x = 400
jerry_y = 300
jerry_speed = 6

# 🐱 Tom (enemigo)
tom_size = 80
try:
    tom_img = pygame.image.load("Tom.png").convert_alpha()
    tom_img = pygame.transform.scale(tom_img, (tom_size, tom_size))
except:
    tom_img = None

tom_x = 100
tom_y = 100
tom_speed = 2  # cambia con dificultad

# 🧀 Quesos
cheese_size = 40
cheeses = []
try:
    cheese_img = pygame.image.load("Queso.png").convert_alpha()
    cheese_img = pygame.transform.scale(cheese_img, (cheese_size, cheese_size))
except:
    cheese_img = None

# 🚫 Items prohibidos
bad_size = 40
bad_items = []
try:
    bad_img = pygame.image.load("Tampa.png").convert_alpha()
    bad_img = pygame.transform.scale(bad_img, (bad_size, bad_size))
except:
    bad_img = None

# 🏆 Puntuación
score = 0
font = pygame.font.SysFont("Arial Black", 28)

# 🎚️ Dificultades
difficulties = {
    "Facil": {"tom_speed": 1, "spawn_cheese": 50, "spawn_bad": 60},
    "Medio": {"tom_speed": 1.5, "spawn_cheese": 30, "spawn_bad": 70},
    "Dificil": {"tom_speed": 2, "spawn_cheese": 25, "spawn_bad": 80}
}
current_difficulty = "Medio"

tom_speed = difficulties[current_difficulty]["tom_speed"]
spawn_cheese = difficulties[current_difficulty]["spawn_cheese"]
spawn_bad = difficulties[current_difficulty]["spawn_bad"]

# 🎭 Dibujar entidades
def draw_jerry(x, y):
    if jerry_img:
        screen.blit(jerry_img, (x, y))
    else:
        pygame.draw.circle(screen, (200, 200, 0), (x + jerry_size//2, y + jerry_size//2), jerry_size//2)

def draw_tom(x, y):
    if tom_img:
        screen.blit(tom_img, (x, y))
    else:
        pygame.draw.rect(screen, (150, 0, 0), (x, y, tom_size, tom_size))

def draw_cheese(x, y):
    if cheese_img:
        screen.blit(cheese_img, (x, y))
    else:
        pygame.draw.rect(screen, YELLOW, (x, y, cheese_size, cheese_size))

def draw_bad(x, y):
    if bad_img:
        screen.blit(bad_img, (x, y))
    else:
        pygame.draw.rect(screen, RED, (x, y, bad_size, bad_size))

# 📜 Bucle principal
running = True
while running:
    # Fondo
    if background:
        screen.blit(background, (0, 0))
    else:
        screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # 🔄 Cambiar dificultad
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                current_difficulty = "Facil"
            elif event.key == pygame.K_2:
                current_difficulty = "Medio"
            elif event.key == pygame.K_3:
                current_difficulty = "Dificil"

            tom_speed = difficulties[current_difficulty]["tom_speed"]
            spawn_cheese = difficulties[current_difficulty]["spawn_cheese"]
            spawn_bad = difficulties[current_difficulty]["spawn_bad"]

    # Movimiento de Jerry
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and jerry_x > 20:
        jerry_x -= jerry_speed
    if keys[pygame.K_RIGHT] and jerry_x < 780 - jerry_size:
        jerry_x += jerry_speed
    if keys[pygame.K_UP] and jerry_y > 60:
        jerry_y -= jerry_speed
    if keys[pygame.K_DOWN] and jerry_y < 580 - jerry_size:
        jerry_y += jerry_speed

    # Movimiento de Tom (persigue a Jerry)
    if tom_x < jerry_x:
        tom_x += tom_speed
    elif tom_x > jerry_x:
        tom_x -= tom_speed
    if tom_y < jerry_y:
        tom_y += tom_speed
    elif tom_y > jerry_y:
        tom_y -= tom_speed

    # Generar quesos
    if random.randint(1, spawn_cheese) == 1:
        cheeses.append([random.randint(30, 770 - cheese_size), random.randint(60, 570 - cheese_size)])

    # Generar items prohibidos
    if random.randint(1, spawn_bad) == 1:
        bad_items.append([random.randint(30, 770 - bad_size), random.randint(60, 570 - bad_size), 120])


    # Recolectar quesos
    for cheese in cheeses[:]:
        if (jerry_x < cheese[0] + cheese_size and
            jerry_x + jerry_size > cheese[0] and
            jerry_y < cheese[1] + cheese_size and
            jerry_y + jerry_size > cheese[1]):
            cheeses.remove(cheese)
            score += 1

    # Colisión con items prohibidos
    for bad in bad_items[:]:
        if (jerry_x < bad[0] + bad_size and
            jerry_x + jerry_size > bad[0] and
            jerry_y < bad[1] + bad_size and
            jerry_y + jerry_size > bad[1]):
            running = False  # pierde

    # Colisión con Tom
    if (jerry_x < tom_x + tom_size and
        jerry_x + jerry_size > tom_x and
        jerry_y < tom_y + tom_size and
        jerry_y + jerry_size > tom_y):
        running = False  # Tom atrapó a Jerry

    # Dibujar objetos
    for cheese in cheeses:
        draw_cheese(cheese[0], cheese[1])
    for bad in bad_items[:]:
    # Dibujar
        draw_bad(bad[0], bad[1])

    # Reducir vida
        bad[2] -= 1
        if bad[2] <= 0:
            bad_items.remove(bad)

    # Dibujar marco
    pygame.draw.rect(screen, GRAY, (10, 50, 780, 540), 8)

    # Dibujar personajes
    draw_jerry(jerry_x, jerry_y)
    draw_tom(tom_x, tom_y)

    # 🏆 Panel superior
    pygame.draw.rect(screen, BLACK, (0, 0, 800, 50))
    score_text = font.render(f"Puntos: {score}", True, YELLOW)
    level_text = font.render(f"Dificultad: {current_difficulty}", True, YELLOW)
    screen.blit(score_text, (20, 10))
    screen.blit(level_text, (500, 10))

    # 📌 Cuadro de instrucciones
    pygame.draw.rect(screen, (30, 30, 30), (230, 560, 340, 35), border_radius=8)
    instr_font = pygame.font.SysFont("Arial", 22)
    instr_text = instr_font.render("1=Fácil  2=Medio  3=Difícil", True, (255, 255, 255))
    screen.blit(instr_text, (240, 565))

    pygame.display.update()
    clock.tick(60)

# Fin del juego
screen.fill(BLACK)
game_over_text = font.render("¡Tom atrapó a Jerry o comió algo prohibido!", True, RED)
score_end = font.render(f"Puntos finales: {score}", True, YELLOW)
screen.blit(game_over_text, (50, 250))
screen.blit(score_end, (250, 300))
pygame.display.update()
pygame.time.wait(4000)

pygame.quit()
sys.exit()
