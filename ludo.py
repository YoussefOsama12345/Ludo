import random
from tkinter import *

import pygame
from PIL import Image, ImageTk

# Main Window
pygame.mixer.init()
window = Tk()
window.title("Ludo")
window.geometry("1920x1080")
window.attributes("-fullscreen", True)
final_number_dice = 0
current_turn = 1
redPlayerNumber = 1
bluePlayerNumber = 2
greenPlayerNumber = 3
yellowPlayerNumber = 4
counter = 1
redPlayerList = []
bluePlayerList = []
greenPlayerList = []
yellowPlayerList = []
rollDiceBtns = {}
dice_labels = {}

gamePositionState = {
    1: (85 + 10, 385),
    2: (145 + 10, 385),
    3: (205 + 10, 385),
    4: (265 + 10, 385),
    5: (325 + 10, 385),
    6: (385 + 10, 325),
    7: (385 + 10, 265),
    8: (385 + 10, 205),
    9: (385 + 10, 145),
    10: (385 + 10, 85),
    11: (385 + 10, 25),
    12: (450 + 10, 25),
    13: (510 + 10, 25),
    14: (510 + 10, 85),
    15: (510 + 10, 145),
    16: (510 + 10, 205),
    17: (510 + 10, 265),
    18: (510 + 10, 325),
    19: (575 + 10, 385),
    20: (635 + 10, 385),
    21: (695 + 10, 385),
    22: (755 + 10, 385),
    23: (815 + 10, 385),
    24: (875 + 10, 385),
    25: (875 + 10, 450),
    26: (875 + 10, 510),
    27: (815 + 10, 510),
    28: (755 + 10, 510),
    29: (695 + 10, 510),
    30: (635 + 10, 510),
    31: (575 + 10, 510),
    32: (515 + 10, 575),
    33: (515 + 10, 635),
    34: (515 + 10, 700),
    35: (515 + 10, 760),
    36: (515 + 10, 820),
    37: (515 + 10, 880),
    38: (450 + 10, 880),
    39: (385 + 10, 880),
    40: (385 + 10, 820),
    41: (385 + 10, 760),
    42: (385 + 10, 700),
    43: (385 + 10, 640),
    44: (385 + 10, 580),
    45: (325 + 10, 520),
    46: (265 + 10, 520),
    47: (205 + 10, 520),
    48: (145 + 10, 520),
    49: (85 + 10, 520),
    50: (30 + 10, 520),
    51: (30 + 10, 455),
    52: (30 + 10, 390),
}

red_road = {
    1: (85 + 10, 450),
    2: (145 + 10, 450),
    3: (205 + 10, 450),
    4: (265 + 10, 450),
    5: (325 + 10, 450),
}

yellow_road = {
    1: (815 + 10, 450),
    2: (755 + 10, 450),
    3: (695 + 10, 450),
    4: (635 + 10, 450),
    5: (575 + 10, 450),
}
blue_road = {
    1: (450 + 10, 85),
    2: (450 + 10, 145),
    3: (450 + 10, 205),
    4: (450 + 10, 265),
    5: (450 + 10, 325),
}
green_road = {
    1: (450 + 10, 820),
    2: (450 + 10, 760),
    3: (450 + 10, 700),
    4: (450 + 10, 640),
    5: (450 + 10, 580),
}

winningPositions = {
    "red": (385 + 10, 450),
    "yellow": (515 + 10, 450),
    "blue": (450 + 10, 385),
    "green": (450 + 10, 520),
}

allPlayerPositions = {
    "red": [(125, 135), (240, 135), (125, 235), (240, 235)],
    "yellow": [(675, 690), (790, 690), (675, 790), (790, 790)],
    "green": [(125, 690), (240, 690), (125, 790), (240, 790)],
    "blue": [(675, 130), (790, 130), (675, 230), (790, 230)],
}

winnerPlayers = {
    "red": 0,
    "yellow": 0,
    "blue": 0,
    "green": 0,
}


# red track positions
red_track_positions = []
for key, value in gamePositionState.items():
    if key <= 51:
        red_track_positions.append(value)
for key, value in red_road.items():
    red_track_positions.append(value)
red_track_positions.append(winningPositions["red"])

# yellow track positions
yellow_track_positions = []
for key, value in gamePositionState.items():
    if key >= 27 and key <= 52:
        yellow_track_positions.append(value)
for key, value in gamePositionState.items():
    if key >= 1 and key <= 25:
        yellow_track_positions.append(value)
for key, value in yellow_road.items():
    yellow_track_positions.append(value)
yellow_track_positions.append(winningPositions["yellow"])

# blue track positions
blue_track_positions = []
for key, value in gamePositionState.items():
    if key >= 14 and key <= 52:
        blue_track_positions.append(value)
for key, value in gamePositionState.items():
    if key >= 1 and key <= 12:
        blue_track_positions.append(value)
for key, value in blue_road.items():
    blue_track_positions.append(value)
blue_track_positions.append(winningPositions["blue"])

# green track positions
green_track_positions = []
for key, value in gamePositionState.items():
    if key >= 40 and key <= 52:
        green_track_positions.append(value)
for key, value in gamePositionState.items():
    if key >= 1 and key <= 38:
        green_track_positions.append(value)
for key, value in blue_road.items():
    green_track_positions.append(value)
green_track_positions.append(winningPositions["green"])


# Function turn
def turn_round(num):
    return (num % 4) + 1


# Function Add player position on move
def setPlayerPosition(button, color, newX, newY):
    global player_index
    if color == "red":
        player_index = redPlayerList.index(button)
    elif color == "blue":
        player_index = bluePlayerList.index(button)
    elif color == "green":
        player_index = greenPlayerList.index(button)
    elif color == "yellow":
        player_index = yellowPlayerList.index(button)
    allPlayerPositions[color][player_index] = (newX, newY)


# Function Count Players Win
def countWinners():
    global allPlayerPositions
    global winningPositions
    global winnerPlayers

    for color, positions in allPlayerPositions.items():
        for position in positions:
            if position == winningPositions[color]:
                winnerPlayers[color] += 1

    return winnerPlayers


# dice image load Function

def load_images():
    dice_faces_resized = []
    for i in range(1, 7):
        image = Image.open(f"D:/LudoGame/assets/images/dices/dice{i}.png")
        image = image.resize((100, 100), Image.Resampling.LANCZOS)
        dice_faces_resized.append(ImageTk.PhotoImage(image))
    return dice_faces_resized


dice_faces = load_images()

def updateTurn():
    global current_turn
    if current_turn == redPlayerNumber:
        rollDiceBtns[1].configure(state="disabled")
        rollDiceBtns[2].configure(state="disabled")
        rollDiceBtns[3].configure(state="disabled")
        rollDiceBtns[4].configure(state="disabled")
        for player in redPlayerList:
            player.config(state="normal")
        for player in greenPlayerList:
            player.config(state="disabled")
        for player in yellowPlayerList:
            player.config(state="disabled")
        for player in bluePlayerList:
            player.config(state="disabled")

    elif current_turn == bluePlayerNumber:
        rollDiceBtns[1].configure(state="disabled")
        rollDiceBtns[2].configure(state="disabled")
        rollDiceBtns[3].configure(state="disabled")
        rollDiceBtns[4].configure(state="disabled")
        for player in redPlayerList:
            player.config(state="disabled")
        for player in greenPlayerList:
            player.config(state="disabled")
        for player in yellowPlayerList:
            player.config(state="disabled")
        for player in bluePlayerList:
            player.config(state="disabled")

    elif current_turn == greenPlayerNumber:
        rollDiceBtns[1].configure(state="disabled")
        rollDiceBtns[2].configure(state="disabled")
        rollDiceBtns[3].configure(state="disabled")
        rollDiceBtns[4].configure(state="disabled")
        for player in redPlayerList:
            player.config(state="disabled")
        for player in greenPlayerList:
            player.config(state="disabled")
        for player in yellowPlayerList:
            player.config(state="disabled")
        for player in bluePlayerList:
            player.config(state="disabled")
    elif current_turn == yellowPlayerNumber:
            rollDiceBtns[1].configure(state="normal")
            rollDiceBtns[2].configure(state="disabled")
            rollDiceBtns[3].configure(state="disabled")
            rollDiceBtns[4].configure(state="disabled")
            for player in redPlayerList:
                player.config(state="disabled")
            for player in greenPlayerList:
                player.config(state="disabled")
            for player in yellowPlayerList:
                player.config(state="disabled")
            for player in bluePlayerList:
                player.config(state="disabled")



# Roll dice Function
def roll_dice(dice_label):
    global current_turn
    global winnerPlayers
    countWinners()
    updateTurn()

    dice_roll_sound = pygame.mixer.Sound("D:/LudoGame/assets/audio/dice_roll.wav")
    dice_roll_sound.play()

    def animate_roll():
        for _ in range(20):
            random_face = random.choice(dice_faces)
            dice_label.config(image=random_face)
            window.update_idletasks()
            window.after(40)

        final_face = random.choice(dice_faces)
        dice_label.config(image=final_face)

        global final_number_dice
        final_number_dice = dice_faces.index(final_face) + 1

        return final_number_dice

    current_turn = turn_round(current_turn)

    return animate_roll()


import random

def monte_carlo_combined_score(player, color,num_simulations=1000):
    current_position = player.place_info()
    x, y = int(current_position["x"]), int(current_position["y"])
    track_positions = {
        "red": red_track_positions,
        "blue": blue_track_positions,
        "green": green_track_positions,
        "yellow": yellow_track_positions,
    }[color]

    if (x, y) not in track_positions:
        return float("-inf")  
    
    current_index = track_positions.index((x, y))
    total_score = 0 

    for _ in range(num_simulations):
        dice_result = random.randint(1, 6)  
        safe_distance = 0
        progress_score = len(track_positions) - current_index
        aggressive_score = 0


        next_index = current_index + dice_result
        if next_index >= len(track_positions):
            progress_score = 100  
        else:
            for opponent_color, opponent_list in {
                "red": redPlayerList,
                "blue": bluePlayerList,
                "green": greenPlayerList,
                "yellow": yellowPlayerList,
            }.items():
                if opponent_color != color:
                    for opponent in opponent_list:
                        opp_position = opponent.place_info()
                        opp_x, opp_y = int(opp_position["x"]), int(opp_position["y"])

                        if (opp_x, opp_y) in track_positions:
                            opp_index = track_positions.index((opp_x, opp_y))
                            if opp_index > current_index and opp_index - current_index <= 6:
                                safe_distance -= 1 
                            else:
                                safe_distance += 1  
                            if opp_index == next_index:
                                aggressive_score += 5 
        
        simulation_score = safe_distance + progress_score + aggressive_score
        total_score += simulation_score

    average_score = total_score / num_simulations
    print(f"Monte Carlo average score for {color}: {average_score}")
    return average_score



def automateTurn():
    global current_turn, final_number_dice, dice_labels

    dice_label = dice_labels[current_turn]

    if current_turn == redPlayerNumber:
        return

    if current_turn == bluePlayerNumber:
        player_list = bluePlayerList
        color = "blue"
    elif current_turn == greenPlayerNumber:
        player_list = greenPlayerList
        color = "green"
    else:
        player_list = yellowPlayerList
        color = "yellow"

    dice_result = roll_dice(dice_label)

    movable_pieces = [
        player for player in player_list if can_move(player, color, dice_result)
    ]

    if movable_pieces:
        player = max(
            movable_pieces, key=lambda p: monte_carlo_combined_score(p, color, dice_result)
        )
        move_player(player, color)
    else:
        print(f"No valid moves for {color} player with dice result {dice_result}.")

    window.after(1000, automateTurn)

    if check_winner():
        print("Game Over!")
        return


def can_move(player, color, dice_result):
    current_position = player.place_info()
    x = int(current_position["x"])
    y = int(current_position["y"])

    prison_coordinates = {
        "red": red_prison_Coordinates,
        "yellow": yellow_prison_coordinates,
        "green": green_prison_coordinates,
        "blue": blue_prison_coordinates,
    }[color]

    if (x - 5, y + 5) in prison_coordinates:
        return dice_result == 6

    track_positions = {
        "red": red_track_positions,
        "yellow": yellow_track_positions,
        "green": green_track_positions,
        "blue": blue_track_positions,
    }[color]

    if (x, y) in track_positions:
        current_index = track_positions.index((x, y))
        return current_index + dice_result < len(track_positions)

    return False


def check_winner():
    for color, count in winnerPlayers.items():
        if count == 4:
            print(f"{color.capitalize()} player wins!")
            return True
    return False


# Function create dice Frame
def create_dice_frame(x, y, color, playerNum):

    dice_frame = Frame(
        window,
        width=300,
        height=320,
        bg="#353535",
    )
    dice_frame.place(x=x, y=y)

    player_name = Label(
        dice_frame,
        fg="white",
        text=f"Player {playerNum}",
        bg="#353535",
        font=("Comic Sans MS", 25, "bold"),
    )
    player_name.place(x=85, y=30)

    dice_label = Label(dice_frame, image=str(dice_faces[0]), bg="#353535")
    dice_label.place(x=95, y=100)

    create_button(color, dice_label, dice_frame)

    dice_labels[playerNum] = dice_label
    return dice_frame


def create_button(color, dice_label, dice_frame):
    global counter
    global rollDiceBtns
    roll_button = Button(
        dice_frame,
        text="Roll Dice",
        font=("Comic Sans MS", 14, "bold"),
        bg=color,
        fg="white",
        command=lambda: roll_dice(dice_label),
        state="disabled",
        relief="raised",
        activebackground=color,
        activeforeground="black",
    )
    roll_button.place(x=100, y=230)
    rollDiceBtns[counter] = roll_button
    counter += 1
    return roll_button


# Function create square
def create_square(x, y, number, bg_color="white"):
    square = Label(
        boardFrame,
        width=7 if number <= 49 and number not in {24, 25, 26} else 6,
        height=3,
        text=str(number),
    )
    square.place(x=x, y=y)
    square.config(bg=bg_color)

    return square


# Function create road square
def create_road(x, y, number, bg_color):
    square_road = Label(boardFrame, width=7, height=3, text=str(number))
    square_road.place(x=x, y=y)
    square_road.config(bg=bg_color)
    return square_road


# Function create prison
def create_prison(x, y, number, bg_color):
    square_prison = Label(boardFrame, width=5, height=2, text=str(number))
    square_prison.place(x=x, y=y)
    square_prison.config(bg=bg_color)
    return square_prison


# Function create triangle
def create_triangle(x, y, bg_color):
    triangle = Label(boardFrame, width=7, height=3, text="Win")
    triangle.place(x=x, y=y)
    triangle.config(bg=bg_color)
    return triangle


# Function create player
def create_player(frame, image, bg_color, x, y, color):
    x = x + 5
    y = y - 5
    button = Button(
        frame,
        image=image,
        bg=bg_color,
        state="disabled",
        activebackground=bg_color,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: move_player(button, color),
    )
    button.place(x=x, y=y)
    return button


def return_to_prison(opponent_color, opponent_button):

    prison_coordinates = {
        "red": red_prison_Coordinates,
        "yellow": yellow_prison_coordinates,
        "green": green_prison_coordinates,
        "blue": blue_prison_coordinates,
    }

    # Get the list of pieces for the opponent color
    opponent_list = {
        "red": redPlayerList,
        "yellow": yellowPlayerList,
        "green": greenPlayerList,
        "blue": bluePlayerList,
    }[opponent_color]

    piece_index = opponent_list.index(opponent_button)
    prison_x, prison_y = prison_coordinates[opponent_color][piece_index]
    opponent_button.place(x=prison_x + 5, y=prison_y - 5)


# Function move player
def move_player(button, color):
    global allPlayerPositions

    for player in redPlayerList:
        player.config(state="disabled")
    for player in greenPlayerList:
        player.config(state="disabled")
    for player in yellowPlayerList:
        player.config(state="disabled")
    for player in bluePlayerList:
        player.config(state="disabled")
    current_position = button.place_info()

    if color == "red":

        x = int(current_position["x"])
        y = int(current_position["y"])

        if (x - 5, y + 5) in red_prison_Coordinates:
            if final_number_dice == 6:
                newX, newY = 95, 385
                button.place(x=newX, y=newY)
                automateTurn()
            else:
                print("You need a 6 to leave the prison!")
                automateTurn()
            return

        if (x, y) in red_track_positions:
            current_index = red_track_positions.index((x, y))
            new_index = current_index + final_number_dice

            if new_index < len(red_track_positions):

                def animate_move(i):
                    global allPlayerPositions

                    if i <= new_index:
                        newX, newY = red_track_positions[i]

                        button.place(x=newX, y=newY)
                        setPlayerPosition(button, color, newX, newY)

                        if i < new_index:
                            button.after(200, animate_move, i + 1)

                        else:
                            for opponent_color, opponent_list in {
                                "red": redPlayerList,
                                "yellow": yellowPlayerList,
                                "green": greenPlayerList,
                                "blue": bluePlayerList,
                            }.items():
                                if opponent_color != color:
                                    for opponent_button in opponent_list:
                                        opp_position = opponent_button.place_info()
                                        opp_x, opp_y = int(opp_position["x"]), int(
                                            opp_position["y"]
                                        )

                                        # If positions match, send the opponent piece to prison
                                        if (opp_x, opp_y) == (newX, newY):

                                            return_to_prison(
                                                opponent_color, opponent_button
                                            )
                                            return

                animate_move(current_index + 1)
                window.after(1500, automateTurn)

            else:
                print("You reached the end of the track or triangle!")
                automateTurn()
        else:
            print("Error: Piece is not on the track.")

    # yellow player
    if color == "yellow":

        x = int(current_position["x"])
        y = int(current_position["y"])

        if (x - 5, y + 5) in yellow_prison_coordinates:
            if final_number_dice == 6:
                newX, newY = 825, 510
                button.place(x=newX, y=newY)
            else:
                print("You need a 6 to leave the prison!")
            return

        if (x, y) in yellow_track_positions:
            current_index = yellow_track_positions.index((x, y))
            new_index = current_index + final_number_dice

            if new_index < len(yellow_track_positions):

                def animate_move(i):
                    if i <= new_index:
                        newX, newY = yellow_track_positions[i]

                        button.place(x=newX, y=newY)
                        setPlayerPosition(button, color, newX, newY)
                        if i < new_index:
                            button.after(200, animate_move, i + 1)
                        else:
                            for opponent_color, opponent_list in {
                                "red": redPlayerList,
                                "yellow": yellowPlayerList,
                                "green": greenPlayerList,
                                "blue": bluePlayerList,
                            }.items():
                                if opponent_color != color:
                                    for opponent_button in opponent_list:
                                        opp_position = opponent_button.place_info()
                                        opp_x, opp_y = int(opp_position["x"]), int(
                                            opp_position["y"]
                                        )

                                        if (opp_x, opp_y) == (newX, newY):

                                            return_to_prison(
                                                opponent_color, opponent_button
                                            )
                                            return

                animate_move(current_index + 1)

            else:
                print("You reached the end of the track or triangle!")
        else:
            print("Error: Piece is not on the track.")

    # blue player
    if color == "blue":

        x = int(current_position["x"])
        y = int(current_position["y"])

        if (x - 5, y + 5) in blue_prison_coordinates:
            if final_number_dice == 6:
                newX, newY = 520, 85
                button.place(x=newX, y=newY)
            else:
                print("You need a 6 to leave the prison!")
            return

        if (x, y) in blue_track_positions:
            current_index = blue_track_positions.index((x, y))
            new_index = current_index + final_number_dice

            if new_index < len(blue_track_positions):

                def animate_move(i):
                    if i <= new_index:
                        newX, newY = blue_track_positions[i]

                        button.place(x=newX, y=newY)
                        setPlayerPosition(button, color, newX, newY)
                        if i < new_index:
                            button.after(200, animate_move, i + 1)
                        else:
                            for opponent_color, opponent_list in {
                                "red": redPlayerList,
                                "yellow": yellowPlayerList,
                                "green": greenPlayerList,
                                "blue": bluePlayerList,
                            }.items():
                                if opponent_color != color:
                                    for opponent_button in opponent_list:
                                        opp_position = opponent_button.place_info()
                                        opp_x, opp_y = int(opp_position["x"]), int(
                                            opp_position["y"]
                                        )

                                        if (opp_x, opp_y) == (newX, newY):

                                            return_to_prison(
                                                opponent_color, opponent_button
                                            )
                                            return

                animate_move(current_index + 1)

            else:
                print("You reached the end of the track or triangle!")
        else:
            print("Error: Piece is not on the track.")

    # green player
    if color == "green":

        x = int(current_position["x"])
        y = int(current_position["y"])

        if (x - 5, y + 5) in green_prison_coordinates:
            if final_number_dice == 6:
                newX, newY = 395, 820
                button.place(x=newX, y=newY)
            else:
                print("You need a 6 to leave the prison!")
            return

        if (x, y) in green_track_positions:
            current_index = green_track_positions.index((x, y))
            new_index = current_index + final_number_dice

            if new_index < len(green_track_positions):

                def animate_move(i):
                    if i <= new_index:
                        newX, newY = green_track_positions[i]

                        button.place(x=newX, y=newY)
                        setPlayerPosition(button, color, newX, newY)
                        if i < new_index:
                            button.after(200, animate_move, i + 1)
                        else:
                            for opponent_color, opponent_list in {
                                "red": redPlayerList,
                                "yellow": yellowPlayerList,
                                "green": greenPlayerList,
                                "blue": bluePlayerList,
                            }.items():
                                if opponent_color != color:
                                    for opponent_button in opponent_list:
                                        opp_position = opponent_button.place_info()
                                        opp_x, opp_y = int(opp_position["x"]), int(
                                            opp_position["y"]
                                        )

                                        if (opp_x, opp_y) == (newX, newY):

                                            return_to_prison(
                                                opponent_color, opponent_button
                                            )
                                            return

                animate_move(current_index + 1)

            else:
                print("You reached the end of the track or triangle!")
        else:
            print("Error: Piece is not on the track.")


# main Frame
mainFrame = Frame(width="1920", height="1080", bg="#202124")
mainFrame.place(x=0, y=0)

# board Frame
boardFrame = Frame(width="950", height="950")
boardFrame.place(x=485, y=50)
boardLabel = Label(boardFrame, bg="#202124")
boardPhoto = PhotoImage(file="D:/LudoGame/assets/images/board/board.png")
boardLabel.config(image=boardPhoto)
boardLabel.pack()

# Controller Frame
frame1 = create_dice_frame(100, 100, "#fe0000", 1)
frame2 = create_dice_frame(1525, 100, "#006fdf", 2)
frame3 = create_dice_frame(100, 620, "#009b1a", 3)
frame4 = create_dice_frame(1525, 620, "#fab22f", 4)


# Red prison
red_prison = {}
red_prison_Coordinates = [(125, 135), (240, 135), (125, 235), (240, 235)]
for number, (x, y) in enumerate(red_prison_Coordinates, start=1):
    red_prison[number] = create_prison(x, y, number, "#fe0000")

# Yellow prison
yellow_prison = {}
yellow_prison_coordinates = [(675, 690), (790, 690), (675, 790), (790, 790)]
for number, (x, y) in enumerate(yellow_prison_coordinates, start=1):
    yellow_prison[number] = create_prison(x, y, number, "#fad22f")

# Green prison
green_prison = {}
green_prison_coordinates = [(125, 690), (240, 690), (125, 790), (240, 790)]
for number, (x, y) in enumerate(green_prison_coordinates, start=1):
    green_prison[number] = create_prison(x, y, number, "#009b1a")

# Blue prison
blue_prison = {}
blue_prison_coordinates = [(675, 130), (790, 130), (675, 230), (790, 230)]
for number, (x, y) in enumerate(blue_prison_coordinates, start=1):
    blue_prison[number] = create_prison(x, y, number, "#006fdf")

# Added Player in board
# player_red
red_player_image = Image.open("D:/LudoGame/assets/images/players/red.png")
red_player_image = red_player_image.resize((30, 45))
red_player_photo = ImageTk.PhotoImage(red_player_image)
red_player1 = create_player(boardFrame, red_player_photo, "#fe0000", 125, 135, "red")
red_player2 = create_player(boardFrame, red_player_photo, "#fe0000", 240, 135, "red")
red_player3 = create_player(boardFrame, red_player_photo, "#fe0000", 125, 235, "red")
red_player4 = create_player(boardFrame, red_player_photo, "#fe0000", 240, 235, "red")


redPlayerList.extend([red_player1, red_player2, red_player3, red_player4])

# player_yellow
yellow_player_image = Image.open("D:/LudoGame/assets/images/players/yellow.png")
yellow_player_image = yellow_player_image.resize((30, 45))
yellow_player_photo = ImageTk.PhotoImage(yellow_player_image)
yellow_player1 = create_player(
    boardFrame, yellow_player_photo, "#fad22f", 675, 690, "yellow"
)
yellow_player2 = create_player(
    boardFrame, yellow_player_photo, "#fad22f", 790, 690, "yellow"
)
yellow_player3 = create_player(
    boardFrame, yellow_player_photo, "#fad22f", 675, 790, "yellow"
)
yellow_player4 = create_player(
    boardFrame, yellow_player_photo, "#fad22f", 790, 790, "yellow"
)

yellowPlayerList.extend(
    [yellow_player1, yellow_player2, yellow_player3, yellow_player4]
)


# player_green
green_player_image = Image.open("D:/LudoGame/assets/images/players/green.png")
green_player_image = green_player_image.resize((30, 45))
green_player_photo = ImageTk.PhotoImage(green_player_image)
green_player1 = create_player(
    boardFrame, green_player_photo, "#009b1a", 125, 690, "green"
)
green_player2 = create_player(
    boardFrame, green_player_photo, "#009b1a", 240, 690, "green"
)
green_player3 = create_player(
    boardFrame, green_player_photo, "#009b1a", 125, 790, "green"
)
green_player4 = create_player(
    boardFrame, green_player_photo, "#009b1a", 240, 790, "green"
)

greenPlayerList.extend([green_player1, green_player2, green_player3, green_player4])

# player_blue
blue_player_image = Image.open("D:/LudoGame/assets/images/players/blue.png")
blue_player_image = blue_player_image.resize((30, 45))
blue_player_photo = ImageTk.PhotoImage(blue_player_image)
blue_player1 = create_player(boardFrame, blue_player_photo, "#006fdf", 675, 130, "blue")
blue_player2 = create_player(boardFrame, blue_player_photo, "#006fdf", 790, 130, "blue")
blue_player3 = create_player(boardFrame, blue_player_photo, "#006fdf", 675, 230, "blue")
blue_player4 = create_player(boardFrame, blue_player_photo, "#006fdf", 790, 230, "blue")

bluePlayerList.extend([blue_player1, blue_player2, blue_player3, blue_player4])

rollDiceBtns[1].configure(state="normal")
window.mainloop()
