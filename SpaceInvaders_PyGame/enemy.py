import random

import pygame

from config import *
from assets import load_image
from bullet import Bullet


# Reto 19
class Enemy:
    """An enemy ship that goes down slowly, moving from side to side, and shoots"""

    def __init__(self, now):
        self.image = load_image(ENEMY_IMAGE, width=ENEMY_WIDTH)
        x = random.randint(0, WIDTH - ENEMY_WIDTH)
        self.rect = self.image.get_rect(bottomleft=(x, 0))  # Start above the screen
        self.mask = pygame.mask.from_surface(self.image)  # For precise collisions
        self.speed_x = random.choice([ENEMY_SPEED, -ENEMY_SPEED])  # Starts going right or left
        self.last_shot_time = now  # Game time of the last shot

    def move(self):
        """Go down slowly and bounce on the left and right edges"""
        self.rect.y += 1
        self.rect.x += self.speed_x
        if self.rect.left < 0 or self.rect.right > WIDTH:
            self.speed_x = -self.speed_x  # Change direction

    def can_shoot(self, now):
        """Return True when enough time has passed since the last shot"""
        return now - self.last_shot_time > ENEMY_SHOOT_DELAY

    def shoot(self, now):
        """Create a bullet that leaves from the bottom of the ship and goes down"""
        self.last_shot_time = now
        return Bullet(self.rect.centerx, self.rect.bottom, ENEMY_BULLET_IMAGE, ENEMY_BULLET_SPEED)

    def is_off_screen(self):
        """Check if the enemy has gone past the bottom of the screen"""
        return self.rect.top > HEIGHT

    def draw(self, surface):
        """Draw the enemy on the given surface"""
        surface.blit(self.image, self.rect)
