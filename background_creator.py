import pygame

def draw_track(screen,coordinates):
    screen.fill((255, 255, 255))
    for x, y in coordinates:
        pygame.draw.circle(screen, (255, 0, 0), (x, y), 55)

    for x, y in coordinates:
        pygame.draw.circle(screen, (0, 0, 0), (x, y), 50)

def guardar_pista(coordinates, screen, file):
    draw_track(screen, coordinates)
    pygame.image.save(screen, file)
    