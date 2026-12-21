from math import sin, cos, tan, exp, atan2, pi, sqrt
import pygame
import numpy as np

class Car:
    def __init__(self, x, y, width, length, theta=pi/2):
        self.x = x
        self.y = y
        self.width = width
        self.length = length
        self.theta = theta
        self.speed = 0
        self.steering = 0
        self.wheelbase = length * 0.7
        self.acceleration = 1000
        self.speed_scale = 500
        self.drag = 1
        self.max_speed = 500
        self.max_steering = 1
        self.steering_deaceleration = 1

        self.velocity_angle = theta
        self.drift = 0
        self.grip = 8
        self.drift_strength = 1

    def update(self, keys, dt):

        acceleration = 1 + self.acceleration / (1 + (self.speed / self.speed_scale)**2)

        if keys[pygame.K_w]:
            self.speed += acceleration * dt / 2.63
        if keys[pygame.K_s]:
            self.speed -= acceleration * dt / 2.63

        self.speed -= self.drag * self.speed * dt

        self.speed = max(-self.max_speed, min(self.speed, self.max_speed))

        if keys[pygame.K_a]:
            self.speed = self.speed - min(200,self.speed*self.steering_deaceleration*dt)
            self.steering = -self.max_steering
        elif keys[pygame.K_d]:
            self.speed = self.speed - min(200,self.speed*self.steering_deaceleration*dt)
            self.steering = self.max_steering
        else:
            self.steering = 0
        
        self.steering /= 1 + 0.005 * abs(self.speed)
        


        if self.steering != 0:
            radius = self.wheelbase / tan(self.steering)
            angular_velocity = self.speed / radius
        else:
            angular_velocity = 0

        self.theta += angular_velocity * dt

        self.drift += max(0, abs(angular_velocity) - 1) * self.drift_strength * dt
        self.drift = min(self.drift, 1)

        self.velocity_angle += angular_velocity * (1 - self.drift) * dt
        self.velocity_angle += (self.theta - self.velocity_angle) * self.grip * dt * self.drift

        self.x += self.speed * sin(self.velocity_angle) * dt
        self.y -= self.speed * cos(self.velocity_angle) * dt

        self.drift *= exp(-2 * dt)

    def get_corners(self):
        ux = sin(self.theta)
        uy = -cos(self.theta)
        vx = cos(self.theta)
        vy = sin(self.theta)

        return [
            (self.x - ux * self.length / 2 - vx * self.width / 2, self.y - uy * self.length / 2 - vy * self.width / 2),
            (self.x + ux * self.length / 2 - vx * self.width / 2, self.y + uy * self.length / 2 - vy * self.width / 2),
            (self.x + ux * self.length / 2 + vx * self.width / 2, self.y + uy * self.length / 2 + vy * self.width / 2),
            (self.x - ux * self.length / 2 + vx * self.width / 2, self.y - uy * self.length / 2 + vy * self.width / 2)
        ]

    def draw(self, screen):
        pygame.draw.polygon(screen, (255, 0, 0), self.get_corners(), 2)
    
    def get_state(self, coordinates):
        return {
            "x": self.x,
            "y": self.y,
            "theta": self.theta,
            "speed": self.speed,
            "steering": self.steering,
            "drift": self.drift,
            "velocity_angle": self.velocity_angle,
            "sensors": self.get_sensors(coordinates)
        }
    
    def check_collision(self, coordinates):
        for x, y in self.get_corners():
            min_distance = min(
                sqrt((x - px)**2 + (y - py)**2)
                for px, py in coordinates
            )

            if min_distance >= 50:
                return True

        return False
    
    def get_sensors(self, coordinates):
        angles = [-pi/2, -3*pi/8, -pi/4, -pi/8, 0,
                pi/8, pi/4, 3*pi/8, pi/2]

        points = np.asarray(coordinates)
        sensors = []

        for angle in angles:
            distance = 0

            while True:
                x = self.x + distance * sin(self.theta + angle)
                y = self.y - distance * cos(self.theta + angle)

                if np.min((points[:, 0] - x)**2 + (points[:, 1] - y)**2) >= 2500:
                    break

                distance += 3

            sensors.append(distance)

        return sensors
        
    def draw_sensors(self, screen, sensors):
        angles = [-pi/2, -3*pi/8, -pi/4, -pi/8, 0,
                pi/8, pi/4, 3*pi/8, pi/2]

        for angle, distance in zip(angles, sensors):
            x = self.x + distance * sin(self.theta + angle)
            y = self.y - distance * cos(self.theta + angle)

            pygame.draw.line(
                screen, (0, 0, 255),
                (self.x, self.y), (x, y), 2
            )

    def draw_velocity(self,screen):
        FONT = pygame.font.SysFont("comicsans", 40)
        velocity_text = FONT.render(f"{round(self.speed,2)} m/s" , 1 , (0,0,0))
        screen.blit(velocity_text,(1000,10))