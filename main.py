import pygame
import random
import math

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Triangulos")

font = pygame.font.SysFont(None, 36)

triangulos = []

def calcular_cateto(c, a):
    if a >= c:
        return None
    return math.sqrt(c*c - a*a)

def generar_triangulo(c, a):
    b = calcular_cateto(c, a)
    if b is None:
        return None

    x = random.randint(0, WIDTH-100)
    y = random.randint(0, HEIGHT-100)

    p1 = (x, y)
    p2 = (x + int(a), y)
    p3 = (x, y + int(b))

    return [p1, p2, p3]

def colision(t1, t2):
    rect1 = pygame.Rect(min(p[0] for p in t1),
                        min(p[1] for p in t1),
                        max(p[0] for p in t1),
                        max(p[1] for p in t1))

    rect2 = pygame.Rect(min(p[0] for p in t2),
                        min(p[1] for p in t2),
                        max(p[0] for p in t2),
                        max(p[1] for p in t2))

    return rect1.colliderect(rect2)

def se_encima(nuevo):
    for t in triangulos:
        if colision(nuevo, t):
            return True
    return False

running = True
input_text = ""
hipotenusa = random.randint(50, 150)

while running:
    screen.fill((0, 0, 0))

    texto = font.render(f"Hipotenusa: {hipotenusa}", True, (255,255,255))
    screen.blit(texto, (20, 20))

    texto2 = font.render(f"Cateto: {input_text}", True, (255,255,255))
    screen.blit(texto2, (20, 60))

    for t in triangulos:
        pygame.draw.polygon(screen, (0,255,0), t)

    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                try:
                    a = float(input_text)
                    nuevo = generar_triangulo(hipotenusa, a)

                    if nuevo and not se_encima(nuevo):
                        triangulos.append(nuevo)
                        hipotenusa = random.randint(50, 150)
                    else:
                        print("PERDISTE 😢")
                        running = False

                except:
                    pass

                input_text = ""

            elif event.key == pygame.K_BACKSPACE:
                input_text = input_text[:-1]
            else:
                input_text += event.unicode

pygame.quit()

