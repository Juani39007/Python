import pygame
import random

from config import *
from assets import load_image

class Obstacle:
    """An obstacle that the player must avoid"""

    def __init__(self):
        size = random.randint(OBSTACLE_MIN_SIZE, OBSTACLE_MAX_SIZE)  # Random size in pixels
        image_name = random.choice(METEOR_IMAGE)  # Random meteor image
        self.image = load_image(image_name, width=size)  # Load and scale the image
        # Reto 17
        self.original_image = self.image  # Image without rotation, every rotation starts from it
        self.angle = 0  # Current rotation in degrees
        # Degrees per frame, from 1 to METEOR_MAX_ROTATION, to the left (1) or to the right (-1)
        self.rotation_speed = random.randint(1, METEOR_MAX_ROTATION) * random.choice([1, -1])
        self.mask = pygame.mask.from_surface(self.image)  # Solid pixels of the image, for precise collisions
        x = random.randint(0, WIDTH - size)
        self.rect = self.image.get_rect(bottomleft=(x, 0))  # Start above the screen
        self.color = random.choice(OBSTACLES_COLORS)  # Random color for the obstacle
        self.speed = random.randint(2, 7)  # Random speed for the obstacle

    def move(self):
        """Move the obstacle down the screen while it rotates"""
        self.rect.y += self.speed
        # Reto 17
        self.angle += self.rotation_speed
        center = self.rect.center  # The rotated image is bigger, so we keep the same center
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        self.rect = self.image.get_rect(center=center)
        self.mask = pygame.mask.from_surface(self.image)  # The solid pixels change when the image rotates

    def is_off_screen(self):
        """Check if the obstacle has moved off the screen"""
        return self.rect.y > HEIGHT

    def draw(self, surface):
        """Draw the obstacle on the given surface"""
        surface.blit(self.image, self.rect)
