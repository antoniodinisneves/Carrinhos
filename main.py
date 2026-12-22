import struct
from pathlib import Path
import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
import pygame

from car import Car
from model import make_weights
import model
from background_creator import guardar_pista 


def main(model_mode, map_file, trainning, genome = None):
    if trainning:
        os.environ["SDL_VIDEODRIVER"] = "dummy"

    pygame.init()
    bin_path = Path(__file__).resolve().parent / "testes" / "testes_bin" / Path(map_file).with_suffix(".bin")

    with open(bin_path, "rb") as f:
        width_map, height_map, count, score_count = struct.unpack("<IIII", f.read(16))
        coordinates = [struct.unpack("<II", f.read(8)) for _ in range(count)]
        score_points = [struct.unpack("<II", f.read(8)) for _ in range(score_count)]

    screen = pygame.display.set_mode((width_map, height_map))
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 36)

    pygame.display.set_caption("Velozes e Gostosos")

    car = Car(coordinates[0][0], coordinates[0][1], 15, 30)

    if model_mode:
        stopped_time = 0
        STOPPED_LIMIT = 3.0
        MIN_SPEED = 1.0

        if genome is None:
            genome = make_weights()

        weights_relu, weights_sigmoid, bias_sigmoid, bias_relu = genome

    score = 0
    running = True
    start_time = pygame.time.get_ticks()

    if trainning:
        BG = pygame.Surface((width_map, height_map))
        BG.fill((255, 255, 255))
    else:
        BG = guardar_pista(coordinates, screen, map_file)

    initial_score_points = len(score_points)

    while running:
        dt = clock.tick(60) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.K_F4:
                running = False

        if model_mode:
            state = car.get_state(coordinates)
            state["score"] = score
            keys = model.get_keys(state, weights_relu, weights_sigmoid, bias_sigmoid, bias_relu, car.max_speed, car.max_steering)

        else:
            pressed = pygame.key.get_pressed()
            keys = {
                pygame.K_w: pressed[pygame.K_w],
                pygame.K_a: pressed[pygame.K_a],
                pygame.K_s: pressed[pygame.K_s],
                pygame.K_d: pressed[pygame.K_d]
            }

        car.update(keys, dt)

        if model_mode:
            if abs(car.speed) < MIN_SPEED:
                stopped_time += dt
            else:
                stopped_time = 0

            if stopped_time >= STOPPED_LIMIT:
                running = False
                score -= 20
                break

        screen.blit(BG, (0,0))

        if car.check_collision(coordinates):
            running = False
            score-=20
            if len(score_points) + 3  >= initial_score_points:
                score -= 40
            break

        for point in score_points[:]:
            if ((car.x - point[0])**2 + (car.y - point[1])**2)**0.5 < 20:
                score_points.remove(point)
                score += 100

                if len(score_points) == 0:
                    elapsed_time = (pygame.time.get_ticks() - start_time) / 1000
                    score += max(0, 1000 - int(10 * elapsed_time))
                    print("win")
                    running = False
                    break

                if len(score_points) + 5  >= initial_score_points:
                    score -= 7

        sensors = car.get_sensors(coordinates)
        if not model_mode:
            if pygame.time.get_ticks() % 1000 < 17:
                print(sensors)


        car.draw_sensors(screen, sensors)
        car.draw(screen)

        pygame.display.flip()

    pygame.quit()

    return score
if __name__ == "__main__":
    main(True,"curva_simples.png", False, None)