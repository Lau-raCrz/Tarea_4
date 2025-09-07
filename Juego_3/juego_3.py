import pygame
import random
import math

# Inicialización
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Juego de Disparos")
clock = pygame.time.Clock()

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (50, 50, 50)



def elegir_dificultad():
    font = pygame.font.SysFont("Arial", 32)
    seleccionando = True
    while seleccionando:
        screen.fill(WHITE)

        titulo = font.render("Elige dificultad:", True, BLACK)
        screen.blit(titulo, (280, 200))
        facil = font.render("1 - Fácil", True, (0, 150, 0))
        medio = font.render("2 - Medio", True, (200, 150, 0))
        dificil = font.render("3 - Difícil", True, (200, 0, 0))

        screen.blit(facil, (330, 260))
        screen.blit(medio, (330, 300))
        screen.blit(dificil, (330, 340))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return 1
                if event.key == pygame.K_2:
                    return 2
                if event.key == pygame.K_3:
                    return 3

# Obtener dificultad
nivel = elegir_dificultad()

# Configuración según dificultad
if nivel == 1:  # Fácil
    enemy_speed = 1
    enemy_spawn_rate = 50  # aparecen más lento
    bonus_spawn_rate = 250
elif nivel == 2:  # Medio
    enemy_speed = 2
    enemy_spawn_rate = 30
    bonus_spawn_rate = 200
else:  # Difícil
    enemy_speed = 3
    enemy_spawn_rate = 25  # aparecen muy rápido
    bonus_spawn_rate = 180

# Fondo
background = pygame.image.load("Fondo.jpg")
background = pygame.transform.scale(background, (800, 600))

# Jugador (nave)
player_img = pygame.image.load("Nave.png")
player_img = pygame.transform.scale(player_img, (100, 100))
player_x = 400
player_y = 500
player_speed = 6

# Enemigos
enemy_img = pygame.image.load("Paloma.png")
enemy_img = pygame.transform.scale(enemy_img, (90, 90))
enemies = []

# Bonus
bonus_img = pygame.image.load("Bomba.png")
bonus_img = pygame.transform.scale(bonus_img, (90, 90))
bonus_items = []

# Balas
bullets = []
bullet_speed = 9

# Explosión
explosions = []  # [x, y, tiempo]

# Puntaje
score = 0
font = pygame.font.SysFont("Arial", 28)



def draw_player(x, y):
    screen.blit(player_img, (x, y))

def draw_enemy(x, y):
    screen.blit(enemy_img, (x, y))

def draw_bullet(x, y):
    pygame.draw.rect(screen, BLACK, (x, y, 6, 12))

def draw_bonus(x, y):
    screen.blit(bonus_img, (x, y))

def draw_explosion(x, y):
    pygame.draw.circle(screen, (255, 150, 0), (x, y), 70)
    pygame.draw.circle(screen, (255, 250, 0), (x, y), 50)



running = True
while running:
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullets.append([player_x + 35, player_y])

    # Movimiento jugador
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < 800 - 70:
        player_x += player_speed

    # Generar enemigos
    if random.randint(1, enemy_spawn_rate) == 1:
        enemies.append([random.randint(0, 740), 0])

    # Generar bonus
    if random.randint(1, bonus_spawn_rate) == 1:
        bonus_items.append([random.randint(0, 750), 0])

    # Mover enemigos
    for enemy in enemies[:]:
        enemy[1] += enemy_speed
        if enemy[1] > 600:
            enemies.remove(enemy)
        else:
            draw_enemy(enemy[0], enemy[1])

    # Mover bonus
    for bonus in bonus_items[:]:
        bonus[1] += enemy_speed
        if bonus[1] > 600:
            bonus_items.remove(bonus)
        else:
            draw_bonus(bonus[0], bonus[1])

    # Mover balas
    for bullet in bullets[:]:
        bullet[1] -= bullet_speed
        if bullet[1] < 0:
            bullets.remove(bullet)
        else:
            draw_bullet(bullet[0], bullet[1])

    # Colisiones bala-enemigo
    for bullet in bullets[:]:
        for enemy in enemies[:]:
            if (bullet[0] < enemy[0] + 60 and
                bullet[0] + 6 > enemy[0] and
                bullet[1] < enemy[1] + 60 and
                bullet[1] + 12 > enemy[1]):
                if bullet in bullets:
                    bullets.remove(bullet)
                if enemy in enemies:
                    enemies.remove(enemy)
                    score += 1

    # Colisiones bala-bonus → explosión
    for bullet in bullets[:]:
        for bonus in bonus_items[:]:
            if (bullet[0] < bonus[0] + 50 and
                bullet[0] + 6 > bonus[0] and
                bullet[1] < bonus[1] + 50 and
                bullet[1] + 12 > bonus[1]):

                if bullet in bullets:
                    bullets.remove(bullet)
                if bonus in bonus_items:
                    bonus_items.remove(bonus)

                explosions.append([bonus[0] + 25, bonus[1] + 25, 20])

                # Eliminar enemigos cercanos
                explosion_radius = 120
                for enemy in enemies[:]:
                    dx = (enemy[0] + 30) - (bonus[0] + 25)
                    dy = (enemy[1] + 30) - (bonus[1] + 25)
                    distance = math.sqrt(dx**2 + dy**2)
                    if distance < explosion_radius:
                        enemies.remove(enemy)
                        score += 2

    # Dibujar explosiones
    for explosion in explosions[:]:
        draw_explosion(explosion[0], explosion[1])
        explosion[2] -= 1
        if explosion[2] <= 0:
            explosions.remove(explosion)

    # Dibujar jugador
    draw_player(player_x, player_y)

    # Dibujar marco sencillo
    pygame.draw.rect(screen, GRAY, (0, 0, 800, 600), 10)

    # Puntaje
    score_text = font.render(f"Puntos: {score}", True, BLACK)
    screen.blit(score_text, (20, 20))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
