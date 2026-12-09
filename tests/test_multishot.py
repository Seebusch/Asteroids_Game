import unittest
from unittest.mock import patch

import pygame

from asteroids.constants import BULLET_SPEED, MULTISHOT_ANGLE, MULTISHOT_FRAMES
from asteroids.game import AsteroidsGame
from models.pickup import MultishotPickup
from models.spaceship import Spaceship


class MultishotTests(unittest.TestCase):
    def setUp(self):
        self.screen = pygame.Surface((1280, 720))
        self.bullets = []
        sprite = pygame.Surface((20, 20))
        sprite.fill("white")
        with patch("models.spaceship.load_sprite", return_value=sprite), patch(
            "models.spaceship.load_sound"
        ):
            self.ship = Spaceship((640, 360), self.bullets.append, self.screen)

    def test_collection_refresh_pause_and_expiry(self):
        game = AsteroidsGame.__new__(AsteroidsGame)
        game.spaceship = self.ship
        near = MultishotPickup(self.ship.position, self.screen)
        far = MultishotPickup((10, 10), self.screen)
        game.pickups = [near, far]
        game.multishot_frames = 10
        game._update_pickups()
        self.assertEqual(game.pickups, [far])
        self.assertEqual(game.multishot_frames, MULTISHOT_FRAMES)
        game._paused = True
        game._process_game_logic()
        self.assertEqual(game.multishot_frames, MULTISHOT_FRAMES)
        for _ in range(MULTISHOT_FRAMES):
            game._update_pickups()
        self.assertEqual(game.multishot_frames, 0)

    def test_volley_and_normal_shot(self):
        self.ship.velocity = pygame.Vector2(2, 1)
        with patch("models.bullet.Bullet.sprite_for", return_value=self.ship.sprite):
            self.ship.shoot(multishot=True)
            self.ship.laser_sound.play.assert_called_once()
            self.assertEqual(len(self.bullets), 3)
            for bullet, angle in zip(self.bullets, (0, -MULTISHOT_ANGLE, MULTISHOT_ANGLE)):
                relative = bullet.velocity - self.ship.velocity
                self.assertAlmostEqual(relative.length(), BULLET_SPEED)
                self.assertAlmostEqual(self.ship.direction.angle_to(relative), angle)
                self.assertEqual(bullet.max_range, self.bullets[0].max_range)
            self.ship.shoot()
            self.assertEqual(len(self.bullets), 4)
