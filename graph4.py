import pygame
import random
import math

pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("I Love You ❤️")

clock = pygame.time.Clock()

particles = []

# Heart shape function
def heart(t):
    x = 16 * math.sin(t) ** 3
    y = -(13 * math.cos(t) - 5 * math.cos(2*t)
          - 2 * math.cos(3*t) - math.cos(4*t))
    return x, y

class Particle:
    def __init__(self):
        t = random.uniform(0, 2 * math.pi)
        x, y = heart(t)
        self.x = WIDTH // 2 + x * 10
        self.y = HEIGHT // 2 + y * 10
        self.size = random.randint(1, 3)
        self.life = random.randint(50, 100)

    def update(self):
        self.life -= 1

    def draw(self):
        color = (0, 150 + random.randint(0, 100), 255)
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), self.size)

running = True

while running:
    screen.fill((0, 0, 0))

    # Add particles
    for _ in range(10):
        particles.append(Particle())

    # Update & draw
    for p in particles[:]:
        p.update()
        p.draw()
        if p.life <= 0:
            particles.remove(p)

    # Text
    font = pygame.font.SysFont("Arial", 40)
    text = font.render("I Love You", True, (0, 200, 255))
    screen.blit(text, (WIDTH//2 - 100, 80))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()
    clock.tick(60)

pygame.quit()