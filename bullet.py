import pygame

from config import *
from assets import load_image


# Reto 15
class Bullet:
    """A laser shot that moves straight up or down"""

    def __init__(self, x, y, image_name, speed):
        self.image = load_image(image_name)
        self.rect = self.image.get_rect(center=(x, y))
        self.mask = pygame.mask.from_surface(self.image)  # Reto 17: solid pixels of the laser
        self.speed = speed  # Negative goes up (player), positive goes down (enemy)

    def move(self):
        """Move the bullet"""
        self.rect.y += self.speed

    def is_off_screen(self):
        """Check if the bullet has left the screen by the top or the bottom"""
        return self.rect.bottom < 0 or self.rect.top > HEIGHT

    def draw(self, surface):
        """Draw the bullet on the given surface"""
        surface.blit(self.image, self.rect)
