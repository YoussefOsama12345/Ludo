"""
player.py

This module defines the Player class, representing a single Ludo player
with multiple pieces of the same color. It coordinates moves and win checks.
"""

from src.core.piece import Piece
from src.core.board import Board
from src.config.settings import PIECES_PER_PLAYER

class Player:
    def __init__(self, color: str, board: Board):
        """
        Initialize a player.

        Args:
            color: The player's color (e.g., 'red', 'blue').
            board: Board instance for path calculations.
        """
        self.color = color
        self.board = board
        self.pieces = [Piece(color, board) for _ in range(PIECES_PER_PLAYER)]
        self.finished_pieces = 0

    def all_pieces_at_base(self) -> bool:
        """Return True if all pieces are still in base."""
        return all(piece.is_at_base() for piece in self.pieces)
        
    def all_pieces_finished(self) -> bool:
        """Return True if all pieces have reached home."""
        return all(piece.has_finished() for piece in self.pieces)

    def enter_piece_to_board(self) -> bool:
        """
        Try to put a piece from base onto the board.
        Returns True if successful, False if no piece is at base.
        """
        
        for piece in self.pieces:
            if piece.is_at_base():
                piece.enter_board()
                return True
        return False

    def move_piece(self, piece_index: int, steps: int) -> bool:
        """
        Move a specific piece by index.

        Args:
            piece_index: The index of the piece to move (0-based).
            steps: Number of steps to move.

        Returns:
            True if the move was successful, False otherwise.
        """

        if not (0 <= piece_index < len(self.pieces)):
            raise ValueError(f"Invalid piece index: {piece_index}")

        piece = self.pieces[piece_index]

        if piece.has_finished():
            return False  # Can't move finished piece

        piece.move(steps)

        if piece.has_finished():
            self.finished_pieces += 1

        return True

    def send_piece_to_base(self, piece_index: int):
        """
        Send a piece back to base (e.g., if captured).
        """

        if not (0 <= piece_index < len(self.pieces)):
            raise ValueError(f"Invalid piece index: {piece_index}")
        piece = self.pieces[piece_index]
        piece.send_to_base()


    def get_active_pieces_positions(self):
        """
        Get positions of all pieces that are on the board or in home stretch.
        """

        return [
            piece.position
            for piece in self.pieces
            if not piece.is_at_base() and not piece.has_finished()
        ]
