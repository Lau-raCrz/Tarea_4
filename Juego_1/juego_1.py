import pygame
import random
import sys

# Inicialización
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Juego de Evasión Mejorado")
clock = pygame.time.Clock()

# 🎨 Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (50, 50, 50)
YELLOW = (255, 215, 0)

# 📸 Fondo
try:
    background = pygame.image.load("Madera.jpg")
    background = pygame.transform.scale(background, (800, 600))
except:
    background = None  # Si no hay imagen, fondo blanco

# 🎮 Jugador
player_size = 80
try:
    player_img = pygame.image.load("Cucaracha.jpg").convert_alpha()
    player_img = pygame.transform.scale(player_img, (player_size, player_size))
except:
    player_img = None

player_x = 400
player_y = 500
player_speed = 7

# 👾 Enemigos
enemy_size = 60
try:
    enemy_img = pygame.image.load("Martillo.png").convert_alpha()
    enemy_img = pygame.transform.scale(enemy_img, (enemy_size, enemy_size))
except:
    enemy_img = None

enemies = []

# 🏆 Puntuación
score = 0
font = pygame.font.SysFont("Arial Black", 28)

# 🎚️ Niveles de dificultad
difficulties = {
    "Facil": {"enemy_speed": 3, "spawn_rate": 25},
    "Medio": {"enemy_speed": 5, "spawn_rate": 20},
    "Dificil": {"enemy_speed": 7, "spawn_rate": 15}
}
current_difficulty = "Medio"  # dificultad inicial

enemy_speed = difficulties[current_difficulty]["enemy_speed"]
spawn_rate = difficulties[current_difficulty]["spawn_rate"]

# 🎭 Dibujar jugador
def draw_player(x, y):
    if player_img:
        screen.blit(player_img, (x, y))
    else:
        pygame.draw.rect(screen, (0, 0, 255), (x, y, player_size, player_size))

# 🎭 Dibujar enemigos
def draw_enemy(x, y):
    if enemy_img:
        screen.blit(enemy_img, (x, y))
    else:
        pygame.draw.rect(screen, (255, 0, 0), (x, y, enemy_size, enemy_size))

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

        # 🔄 Cambiar dificultad con teclas
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                current_difficulty = "Facil"
            elif event.key == pygame.K_2:
                current_difficulty = "Medio"
            elif event.key == pygame.K_3:
                current_difficulty = "Dificil"

            # actualizar parámetros al cambiar dificultad
            enemy_speed = difficulties[current_difficulty]["enemy_speed"]
            spawn_rate = difficulties[current_difficulty]["spawn_rate"]

    # Movimiento del jugador
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 20:  # límite izquierdo con marco
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < 780 - player_size:  # límite derecho con marco
        player_x += player_speed

    # Generar enemigos
    if random.randint(1, spawn_rate) == 1:
        enemies.append([random.randint(20, 780 - enemy_size), 0])

    # Mover y dibujar enemigos
    for enemy in enemies[:]:
        enemy[1] += enemy_speed
        if enemy[1] > 580:  # límite inferior con marco
            enemies.remove(enemy)
            score += 1
        else:
            draw_enemy(enemy[0], enemy[1])

        # Colisiones
        if (player_x < enemy[0] + enemy_size and
            player_x + player_size > enemy[0] and
            player_y < enemy[1] + enemy_size and
            player_y + player_size > enemy[1]):
            running = False

    # Dibujar marco alrededor del área de juego
    pygame.draw.rect(screen, GRAY, (10, 10, 780, 580), 8)  # grosor del marco = 8 px

    # Dibujar jugador
    draw_player(player_x, player_y)

    # 🏆 Panel superior con puntuación y nivel
    pygame.draw.rect(screen, BLACK, (0, 0, 800, 50))  # barra negra superior
    score_text = font.render(f"Puntos: {score}", True, YELLOW)
    level_text = font.render(f"Dificultad: {current_difficulty}", True, YELLOW)
    screen.blit(score_text, (20, 10))
    screen.blit(level_text, (500, 10))


    pygame.draw.rect(screen, (10, 15, 15), (10, 50, 300, 60), border_radius=8)  # rectángulo oscuro
    instr_font = pygame.font.SysFont("Arial", 22, YELLOW)
    instr_text1 = instr_font.render("1 = Fácil   2 = Medio   3 = Difícil", True, (255, 255, 255))
    screen.blit(instr_text1, (15, 60))   


    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
