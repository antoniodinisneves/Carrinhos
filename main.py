import pygame
import struct
from pathlib import Path

from car import Car
from model import make_weights
import model
from background_creator import guardar_pista 
import background_creator

pygame.init()

bin_path = Path(__file__).resolve().parent / "testes" / "testes_bin" / "circulo.bin"

with open(bin_path, "rb") as f:
    width_map, height_map, count, score_count = struct.unpack("<IIII", f.read(16))
    coordinates = [struct.unpack("<II", f.read(8)) for _ in range(count)]
    score_points = [struct.unpack("<II", f.read(8)) for _ in range(score_count)]

screen = pygame.display.set_mode((width_map, height_map))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

pygame.display.set_caption("Velozes e Gostosos")

car = Car(coordinates[0][0], coordinates[0][1], 15, 30)

model_mode = False
if model_mode:
    weights_relu, weights_sigmoid, bias_sigmoid, bias_relu = make_weights()

score = 0
running = True
start_time = pygame.time.get_ticks()

guardar_pista(coordinates, screen, "gay.png")
BG = pygame.image.load("gay.png")

while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT or event.type == pygame.K_F4:
            running = False

    if model_mode:
        state = car.get_state(coordinates)
        state["score"] = score
        keys = model.get_keys(state, weights_relu, weights_sigmoid, bias_sigmoid, bias_relu)
    else:
        pressed = pygame.key.get_pressed()
        keys = {
            pygame.K_w: pressed[pygame.K_w],
            pygame.K_a: pressed[pygame.K_a],
            pygame.K_s: pressed[pygame.K_s],
            pygame.K_d: pressed[pygame.K_d]
        }

    car.update(keys, dt)

    screen.blit(BG, (0,0))
    # screen.fill((255, 255, 255))

    if car.check_collision(coordinates):
        running = False
        score-=10
        break

    # for x, y in coordinates:
    #     pygame.draw.circle(screen, (255, 0, 0), (x, y), 55)

    # for x, y in coordinates:
    #     pygame.draw.circle(screen, (0, 0, 0), (x, y), 50)


    for point in score_points[:]:
        if ((car.x - point[0])**2 + (car.y - point[1])**2)**0.5 < 20:
            score_points.remove(point)
            score += 1

            if len(score_points) == 0:
                elapsed_time = (pygame.time.get_ticks() - start_time) / 1000
                score += max(0, 1000 - int(10 * elapsed_time))
                print("win")
                running = False
                break

    sensors = car.get_sensors(coordinates)
    if pygame.time.get_ticks() % 1000 < 17:
        print(sensors)


    car.draw_sensors(screen, sensors)
    car.draw_velocity(screen)
    car.draw(screen)

    pygame.display.flip()

print(f"Final Score: {score}")

pygame.quit()