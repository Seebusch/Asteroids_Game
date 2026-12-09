import os
import unittest
from unittest.mock import patch

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame

from asteroids.constants import MAX_BOMB_CHARGES, MULTISHOT_DROP_CHANCE, WAVE_CLEAR_FRAMES
from asteroids.game import AsteroidsGame
from models.asteroid import Asteroid
from models.pickup import BombPickup


class BombTests(unittest.TestCase):
    def setUp(self):
        self.game = AsteroidsGame()
        self.game.asteroids.clear()
        self.addCleanup(pygame.quit)

    def rock(self, offset, size):
        game = self.game
        rock = Asteroid(game.spaceship.position + (offset, 0), game.asteroids.append,
                        game.screen, size=size)
        game.asteroids.append(rock)
        return rock

    def test_blast_hits_once_and_leaves_fragments(self):
        game = self.game
        self.rock(100, 3)
        self.rock(-100, 1)
        distant = self.rock(400, 1)
        game.bomb_charges = 1
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_b))
        game._handle_input()
        game._draw()
        self.assertEqual(game.score.points, 120)
        self.assertIn(distant, game.asteroids)
        self.assertEqual(sorted(a.size for a in game.asteroids), [1, 2, 2])
        game._use_bomb()
        self.assertEqual(game.score.points, 120)
        self.assertEqual(game.bomb_charges, 0)

    def test_drop_collection_cap_and_wave_clear(self):
        game = self.game
        with patch("asteroids.game.random.random", return_value=MULTISHOT_DROP_CHANCE):
            game._destroy_asteroid(self.rock(0, 1))
        self.assertIsInstance(game.pickups[0], BombPickup)
        game.bomb_charges = MAX_BOMB_CHARGES
        game._update_pickups()
        self.assertEqual(len(game.pickups), 1)
        game.bomb_charges -= 1
        game._update_pickups()
        self.assertEqual(game.bomb_charges, MAX_BOMB_CHARGES)
        self.assertFalse(game.pickups)
        self.rock(110, 1)
        game._paused = True
        game._use_bomb()
        self.assertEqual(game.bomb_charges, MAX_BOMB_CHARGES)
        game._paused = False
        game._use_bomb()
        game._process_game_logic()
        self.assertEqual(game._wave_delay, WAVE_CLEAR_FRAMES)
        game._use_bomb()
        for _ in range(WAVE_CLEAR_FRAMES):
            game._process_game_logic()
        self.assertEqual(game.level, 2)
        self.assertEqual(game.bomb_charges, MAX_BOMB_CHARGES - 1)
        game._restart()
        self.assertEqual(game.bomb_charges, 0)
