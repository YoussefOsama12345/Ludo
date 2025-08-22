# game.py
"""
Main game manager for Ludo.
Controls the game flow, turn order, dice rolls, and applying rules.
"""

from src.core.board import Board
from src.core.dice import Dice
from src.core.rules import Rules
from src.core.player import Player

class Game:
    """Manages the Ludo game flow."""

    def __init__(self, players_info):
        """
        Args:
            players_info: List of tuples [(color, name), ...]
        """
        self.board = Board()
        self.dice = Dice()
        self.rules = Rules(self.board)
        self.players = [Player(color, name, self.board) for color, name in players_info]
        self.current_player_index = 0
        self.winner = None

    def next_turn(self):
        """Switch to the next player's turn."""
        self.current_player_index = (self.current_player_index + 1) % len(self.players)

    def play_turn(self):
        """Play one turn for the current player."""
        player = self.players[self.current_player_index]
        print(f"\n--- {player.name}'s turn ({player.color}) ---")

        roll = self.dice.roll()
        print(f"Dice rolled: {roll}")

        movable_pieces = [
            piece for piece in player.pieces
            if self.rules.can_move_piece(piece, roll)
        ]

        if not movable_pieces:
            print("No valid moves. Turn skipped.")
            self.next_turn()
            return

        piece_to_move = movable_pieces[0]

        if piece_to_move.is_at_base():
            start_pos = self.board.get_start_pos(player.color)
            piece_to_move.position = start_pos
            piece_to_move.in_base = False
            print(f"{player.name} entered a piece onto the board at position {start_pos}")
        else:
            new_pos = self.board.move_piece(player.color, piece_to_move.position, roll)
            piece_to_move.position = new_pos
            print(f"{player.name} moved a piece to position {new_pos}")

        
        all_other_pieces = [
            p for other in self.players if other != player for p in other.pieces
        ]

        if self.rules.is_capture(piece_to_move, all_other_pieces):
            for other in self.players:
                for op in other.pieces:
                    if op.position == piece_to_move.position and op.color != piece_to_move.color:
                        op.send_to_base()
                        print(f"{player.name} captured a piece of {other.name}!")

        if self.rules.has_won(player.pieces):
            self.winner = player
            print(f"🎉 {player.name} has won the game!")
            return

        if roll != 6:
            self.next_turn()

    def start(self):
        """Run the game loop until a winner is found."""
        print("Starting Ludo Game!")
        while not self.winner:
            self.play_turn()

if __name__ == "__main__":
    # Example setup with 2 players
    players_info = [
        ("red", "Alice"),
        ("blue", "Bob")
    ]
    game = Game(players_info)
    game.start()
