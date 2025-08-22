
import numpy as np
from typing import Dict, Set
from src.config.settings import BOARD_PATH_LENGTH, SAFE_ZONE_POSITIONS, START_POSITIONS, HOME_ENTRY_POSITIONS

class Board:
    def __init__(self) -> None:
        """Initialize board paths, safe zones, start, and home entry positions."""
        self.paths: Dict[str, np.ndarray] = {
            "red": np.arange(BOARD_PATH_LENGTH),
            "blue": np.arange(BOARD_PATH_LENGTH),
            "green": np.arange(BOARD_PATH_LENGTH),
            "yellow": np.arange(BOARD_PATH_LENGTH),
        }

        self.safe_zones: Dict[str, Set[int]] = {
            "red": SAFE_ZONE_POSITIONS["red"],
            "blue": SAFE_ZONE_POSITIONS["blue"],
            "green": SAFE_ZONE_POSITIONS["green"],
            "yellow": SAFE_ZONE_POSITIONS["yellow"],
        }

        self.start_positions: Dict[str, int] = {
            "red": START_POSITIONS["red"],
            "blue": START_POSITIONS["blue"],
            "green": START_POSITIONS["green"],
            "yellow": START_POSITIONS["yellow"],
        }
        
        self.home_entry: Dict[str, int] = {
            "red": HOME_ENTRY_POSITIONS["red"],
            "blue": HOME_ENTRY_POSITIONS["blue"],
            "green": HOME_ENTRY_POSITIONS["green"],
            "yellow": HOME_ENTRY_POSITIONS["yellow"],
        }


    def _validate_color(self, color: str) -> None:
        """Raise error if the color is invalid."""
        if color not in self.paths:
            raise ValueError(
                f"Unknown color '{color}'. Valid colors: {list(self.paths.keys())}"
            )

    def _validate_position(self, pos: int) -> None:
        """Raise error if position is out of range or not an integer."""
        if not isinstance(pos, int):
            raise TypeError("Position must be an integer")
        if pos < 0 or pos >= BOARD_PATH_LENGTH:
            raise ValueError(
                f"Position {pos} must be in range [0, {BOARD_PATH_LENGTH - 1}]"
            )
            
    def move_piece(self, color: str, current_pos: int, steps: int) -> int:
        """Return new position after moving forward `steps` (wraps around)."""
        self._validate_color(color)
        self._validate_position(current_pos)
        return (current_pos + steps) % BOARD_PATH_LENGTH


    def is_safe(self, color: str, pos: int) -> bool:
        """Return True if position is a safe square for given color."""
        self._validate_color(color)
        self._validate_position(pos)
        return pos in self.safe_zones[color]


    def is_home(self, color: str, pos: int) -> bool:
        """Return True if position is the home-entry square for given color."""
        self._validate_color(color)
        self._validate_position(pos)
        return pos == self.home_entry[color]


    def get_start_pos(self, color: str) -> int:
        """Return the start position index for given color."""
        self._validate_color(color)
        return self.start_positions[color]


    def get_home_entry(self, color: str) -> int:
        """Return the home-entry position index for given color."""
        self._validate_color(color)
        return self.home_entry[color]
        

    def calculate_path_distance(self, color: str, from_pos: int, to_pos: int) -> int:
        """Return steps needed to move from `from_pos` to `to_pos` on loop."""
        self._validate_color(color)
        self._validate_position(from_pos)
        self._validate_position(to_pos)
        if to_pos >= from_pos:
            return to_pos - from_pos
        return (BOARD_PATH_LENGTH - from_pos) + to_pos
