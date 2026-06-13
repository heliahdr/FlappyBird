import pygame
import random
import sys

pygame.init()

screen = pygame.display.set_mode((600, 500))
clock = pygame.time.Clock()

bird = pygame.Rect(100, 300, 40, 40)

pipes = []

gravity = 0
score = 0

Running = True

while Running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                gravity = -8

    # bird
    gravity += 0.5
    bird.y += gravity

    # creating pipes
    if random.randint(1, 100) == 1:
        pipe = pygame.Rect(600, random.randint(300, 600), 80, 400)
        pipes.append(pipe)

    # moving pipes
    for pipe in pipes:
        pipe.x -= 5

    # collision
    for pipe in pipes:
        if bird.colliderect(pipe):
            print("Game Over")

    # drawing
    screen.fill("skyblue")

    pygame.draw.rect(screen, "yellow", bird)

    for pipe in pipes:
        pygame.draw.rect(screen, "green", pipe)

    pygame.display.update()
    clock.tick(60)
    
pygame.quit()
