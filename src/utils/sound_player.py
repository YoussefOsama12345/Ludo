# sound_loader.py
"""
Sound loader and player for the Ludo game.
Uses pygame.mixer to load and play sound effects.
"""

import os
import pygame


class SoundLoader:
    """Class for loading and playing sound effects."""

    def __init__(self, sounds_dir: str = "assets/sounds") -> None:
        """
        Initialize the sound loader and pygame mixer.
        """

        self.sounds_dir = sounds_dir
        self.cache = {}
        pygame.mixer.init()

    def load_sound(self, filename: str) -> pygame.mixer.Sound:
        """
        Load a sound file and return it as a pygame Sound object.
        If already loaded, return it from the cache.
        """

        if filename in self.cache:
            return self.cache[filename]

        path = os.path.join(self.sounds_dir, filename)
        if not os.path.exists(path):
            raise FileNotFoundError(f"Sound not found: {path}")

        sound = pygame.mixer.Sound(path)
        self.cache[filename] = sound
        return sound

    def play_sound(self, filename: str) -> None:
        """
        Play a sound by filename.
        """
        
        sound = self.load_sound(filename)
        sound.play()

    def preload_sounds(self, filenames: list[str]) -> None:
        """
        Preload multiple sounds into the cache.
        """

        for name in filenames:
            self.load_sound(name)
