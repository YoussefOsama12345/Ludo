# rules.py
"""
Rules module for Ludo game.
Contains the logic for validating moves, capturing pieces, entering home, and checking win conditions.
"""

from typing import List
from src.core.board import Board
from src.core.piece import Piece

class Rules:
    """Ludo rules engine."""

    def __init__(self, board: Board) -> None:
        self.board = board

    def can_enter_board(self, piece: Piece, dice_roll: int) -> bool:
        """
        Check if a piece can enter the board from its base.
        In Ludo, usually the piece can enter only if dice roll is 6.
        """
        
        return piece.is_at_base() and dice_roll == 6

    def can_move_piece(self, piece: Piece, dice_roll: int) -> bool:
        """
        Check if a move is valid:
        - The piece must be on the board or able to enter.
        - The move must not exceed home stretch.
        """

        if piece.is_at_base():
            return self.can_enter_board(piece, dice_roll)
        
        # Check home stretch limit
        new_pos = self.board.move_piece(piece.color, piece.position, dice_roll)
        if piece.is_in_home_stretch():
            return (piece.home_index + dice_roll) <= piece.max_home_index
        
        return True

    def is_capture(self, piece: Piece, other_pieces: List[Piece]) -> bool:
        """
        Check if the piece lands on another player's piece.
        Can't capture in safe zones.
        """

        for other in other_pieces:
            if (other.color != piece.color and 
                other.position == piece.position and
                not self.board.is_safe(piece.color, piece.position)):
                return True
        return False

    def has_won(self, player_pieces: List[Piece]) -> bool:
        """
        Check if a player has all pieces in the home stretch final position.
        """

        return all(piece.is_at_home() for piece in player_pieces)
