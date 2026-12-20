
import pygame
import struct
import math
from pathlib import Path

pygame.init()

bin_path = Path(__file__).resolve().parent / "testes" / "testes_bin" / "1_reta.bin"

with open(bin_path, "rb") as f:
    width_map, height_map, count = struct.unpack("<III", f.read(12))
    coordinates = [struct.unpack("<II", f.read(8)) for _ in range(count)]

screen = pygame.display.set_mode((width_map, height_map))
clock = pygame.time.Clock()

cx, cy = width_map // 2, height_map // 2
width, length = 100, 200
theta = 0

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    angle = math.radians(theta)

    movement = (keys[pygame.K_s] - keys[pygame.K_w]) * 2

    cx += movement * math.sin(angle)
    cy += movement * math.cos(angle)

    theta += (keys[pygame.K_a] - keys[pygame.K_d]) * 2


    width = max(2, width)
    length = max(2, length)

    angle = math.radians(theta)
    ux, uy = math.sin(angle), math.cos(angle)
    vx, vy = math.cos(angle), -math.sin(angle)

    corners = [
        (cx + a * width / 2 * vx + b * length / 2 * ux,
         cy + a * width / 2 * vy + b * length / 2 * uy)
        for a, b in [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    ]


    screen.fill((255, 255, 255))

    for x, y in coordinates:
        screen.set_at((x, y), (0, 0, 0))

    pygame.draw.polygon(screen, (80, 160, 255), corners, 2)
    pygame.draw.circle(screen, (255, 0, 0), (round(cx), round(cy)), 4)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
