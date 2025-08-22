"""
Dice module for Ludo game.
Handles rolling the dice and generating values between 1 and 6.
"""

import random

class Dice:
    """A standard 6-sided dice for the Ludo game."""

    def __init__(self) -> None:
        self.last_roll = None  # Store last rolled value

    def roll(self) -> int:
        """Roll the dice and return a random number between 1 and 6."""
        self.last_roll = random.randint(1, 6)
        return self.last_roll

    def get_last_roll(self) -> int:
        """Get the last rolled number without rolling again."""
        return self.last_roll
