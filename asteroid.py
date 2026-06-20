import pygame
import random
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "White", self.position, self.radius, LINE_WIDTH)
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return "this was a small asteroid and we're done."

        log_event("asteroid_split")

        random_angle = random.uniform(20, 50)
        first_vel = self.velocity.rotate(random_angle)
        second_vel = self.velocity.rotate(-random_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        
        first_ast = Asteroid(self.position.x, self.position.y, new_radius)
        first_ast.velocity = first_vel * 1.2
        second_ast = Asteroid(self.position.x, self.position.y, new_radius)
        second_ast.velocity = second_vel * 1.2

    def update(self, dt):
        self.position += self.velocity * dt

    