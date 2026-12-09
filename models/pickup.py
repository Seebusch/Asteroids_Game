import pygame

from asteroids.utils import window_scale
from models.models import GameObject


class Pickup(GameObject):
    def __init__(self, position, screen):
        super().__init__(position, self._sprite(screen), (0, 0))

    def _sprite(self, screen):
        radius = max(3, round(13 * window_scale(screen)))
        sprite = pygame.Surface((2 * radius, 2 * radius), pygame.SRCALPHA)
        self.draw_icon(sprite, radius)
        return sprite

    def rescale(self, screen):
        self.sprite = self._sprite(screen)
        self.radius = self.sprite.get_width() / 2


class MultishotPickup(Pickup):
    @staticmethod
    def draw_icon(sprite, radius):
        center = (radius, radius)
        pygame.draw.circle(sprite, "darkcyan", center, radius)
        for x in (radius // 2, radius, radius + radius // 2):
            pygame.draw.line(sprite, "white", (radius, radius * 3 // 2),
                             (x, radius // 2), max(1, radius // 6))


class BombPickup(Pickup):
    @staticmethod
    def draw_icon(sprite, radius):
        pygame.draw.circle(sprite, "darkorange", (radius, radius), radius)
        pygame.draw.circle(sprite, "black", (radius, radius), max(1, radius // 2))
        pygame.draw.line(sprite, "black", (radius, radius),
                         (radius * 3 // 2, radius // 3), max(1, radius // 5))
