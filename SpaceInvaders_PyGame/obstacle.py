import pygame
import random

from config import *
from assets import load_image

class Obstacle:
    """An obstacle that the player must avoid"""

    def __init__(self, size=None, center=None, speed_x=0):
        # Reto 18: the pieces of a broken meteor receive their size, position and sideways speed
        if size is None:
            size = random.randint(OBSTACLE_MIN_SIZE, OBSTACLE_MAX_SIZE)  # Random size in pixels
        self.size = size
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
        # Reto 18
        if center is not None:
            self.rect.center = center  # The pieces appear where the broken meteor was
        self.speed_x = speed_x  # Sideways speed (0 for normal meteors)
        self.color = random.choice(OBSTACLES_COLORS)  # Random color for the obstacle
        self.speed = random.randint(2, 7)  # Random speed for the obstacle

    def move(self):
        """Move the obstacle down the screen while it rotates"""
        self.rect.y += self.speed
        self.rect.x += self.speed_x  # Reto 18
        # Reto 17
        self.angle += self.rotation_speed
        center = self.rect.center  # The rotated image is bigger, so we keep the same center
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        self.rect = self.image.get_rect(center=center)
        self.mask = pygame.mask.from_surface(self.image)  # The solid pixels change when the image rotates

    # Reto 18
    def split(self):
        """Break a big meteor into two smaller pieces. Small meteors do not break (empty list)"""
        if self.size < METEOR_SPLIT_SIZE:
            return []
        piece_size = self.size // 2
        left_piece = Obstacle(piece_size, self.rect.center, -METEOR_PIECE_SPEED)
        right_piece = Obstacle(piece_size, self.rect.center, METEOR_PIECE_SPEED)
        return [left_piece, right_piece]

    def is_off_screen(self):
        """Check if the obstacle has moved off the screen"""
        return self.rect.y > HEIGHT

    def draw(self, surface):
        """Draw the obstacle on the given surface"""
        surface.blit(self.image, self.rect)
