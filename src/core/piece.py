"""
piece.py

This module defines the Piece class, representing a single Ludo token
belonging to a player. It handles movement, capturing, and checking win state.
"""

from src.config.settings import BOARD_PATH_LENGTH, HOME_STRETCH_PATHS
from src.core.board import Board

class Piece:
    def __init__(self, color: str, board: Board) -> None:
        """
        Initialize a piece.
        
        Args:
            color: Color of the player who owns this piece.
            board: Board instance used for path calculations.
        """

        self.color = color
        self.board = board
        self.position = None  
        self.steps_moved = 0 
        self.finished = False


    def is_in_base(self) -> bool:
        """Return True if the piece is still in base (not on the board)."""
        return self.position is None

    
    def enter_board(self) -> None:
        """Place the piece at its starting position on the board."""
        if not self.is_in_base():
            raise ValueError("Piece is already on the board")
        self.position = self.board.get_start_pos(self.color)
        self.steps_moved = 0

    
    def move(self, steps: int):
        """
        Move the piece forward by `steps`.
        Handles entering the home stretch if needed.
        """
        if self.is_at_base():
            raise ValueError("Cannot move a piece from base without entering the board.")

        # If already finished, can't move
        if self.finished:
            return

        self.steps_moved += steps

        # Check if piece reached home
        if self.steps_moved == BOARD_PATH_LENGTH + HOME_STRETCH_PATHS:
            self.finished = True
            self.position = None  # No longer on the board
            return

        # If still in main loop
        if self.steps_moved < BOARD_PATH_LENGTH:
            self.position = self.board.move_piece(self.color, self.position, steps)
        else:
            # Enter home stretch
            home_steps = self.steps_moved - BOARD_PATH_LENGTH
            if home_steps <= HOME_STRETCH_PATHS:
                self.position = f"home-{home_steps}"
            else:
                # Overshoot, invalid move in Ludo
                self.steps_moved -= steps

    def send_to_base(self):
        """Send the piece back to base (e.g., if captured)."""
        self.position = None
        self.steps_moved = 0
        

    def has_finished(self) -> bool:
        """Return True if the piece has reached home."""
        return self.finished