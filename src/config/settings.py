"""Global configuration constants for the Ludo game.

This module centralizes tweakable values for UI, board geometry, assets,
rules, and development toggles. Keeping these settings in one place makes it
easy to adjust behavior without modifying the rest of the codebase.
"""

# ===============================
# UI Settings
# ===============================

WINDOW_TITLE = "Ludo Game"
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 800
BG_COLOR = "#f0f0f0"  # Main window background color

# ===============================
# Board Settings
# ===============================

BOARD_IMAGE = "assets/images/board/board.png"  # Board background image path
CELL_SIZE = 40  # Size of a single logical cell in pixels
BOARD_PATH_LENGTH = 56  # Number of squares on the main circular path

SAFE_ZONE_POSITIONS = {
    "red": {0, 8, 13, 21, 26, 34, 39, 47},
    "blue": {0, 8, 13, 21, 26, 34, 39, 47},
    "green": {0, 8, 13, 21, 26, 34, 39, 47},
    "yellow": {0, 8, 13, 21, 26, 34, 39, 47},
} 

START_POSITIONS = {
    "red": 0,
    "blue": 14,
    "green": 28,
    "yellow": 42,
} 

HOME_ENTRY_POSITIONS = {
    "red": 51,
    "blue": 9,
    "green": 23,
    "yellow": 37,
} 

HOME_STRETCH_PATHS = {
    "red":    [100, 101, 102, 103, 104, 105],  
    "blue":   [110, 111, 112, 113, 114, 115],
    "green":  [120, 121, 122, 123, 124, 125],
    "yellow": [130, 131, 132, 133, 134, 135],
}

# ===============================
# 🧩 Piece Settings
# ===============================

PIECE_IMAGES = {
    "red": "assets/images/players/red.png",
    "blue": "assets/images/players/blue.png",
    "green": "assets/images/players/green.png",
    "yellow": "assets/images/players/yellow.png",
}

PIECE_MOVE_DELAY = 100  # Animation delay per step in milliseconds
PLAYER_COLORS = ["red", "blue", "green", "yellow"]

# ===============================
# 🎲 Dice Settings
# ===============================

DICE_IMAGES = [
    "assets/images/dices/dice1.png",
    "assets/images/dices/dice2.png",
    "assets/images/dices/dice3.png",
    "assets/images/dices/dice4.png",
    "assets/images/dices/dice5.png",
    "assets/images/dices/dice6.png",
]

DICE_ROLL_SOUND = "assets/audio/dice_roll.wav"

# ===============================
# 📜 Rules Settings
# ===============================

NUMBER_OF_PLAYERS = 4
PIECES_PER_PLAYER = 4
NEED_SIX_TO_START = True
MAX_ROLLS_WITHOUT_MOVE = 3

# ===============================
# 🔊 Audio Settings (optional)
# ===============================

SOUND_ENABLED = True

# Optional sounds. Provide files in `assets/audio/` or leave as None.
WIN_SOUND = None  # e.g., "assets/audio/win.wav"
CAPTURE_SOUND = None  # e.g., "assets/audio/capture.wav"

# ===============================
# 🛠 Development Settings
# ===============================

DEBUG_MODE = False  # If True, enable additional debug logging
