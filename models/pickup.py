import pygame

from asteroids.utils import window_scale
from models.models import GameObject


class MultishotPickup(GameObject):
    def __init__(self, position, screen):
        super().__init__(position, self._sprite(screen), (0, 0))

    @staticmethod
    def _sprite(screen):
        radius = max(3, round(13 * window_scale(screen)))
        sprite = pygame.Surface((2 * radius, 2 * radius), pygame.SRCALPHA)
        center = (radius, radius)
        pygame.draw.circle(sprite, "darkcyan", center, radius)
        for x in (radius // 2, radius, radius + radius // 2):
            pygame.draw.line(sprite, "white", (radius, radius * 3 // 2),
                             (x, radius // 2), max(1, radius // 6))
        return sprite

    def rescale(self, screen):
        self.sprite = self._sprite(screen)
        self.radius = self.sprite.get_width() / 2
