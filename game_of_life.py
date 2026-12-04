#Build a data structure to store the board state
import random

def dead_state(width, height):
    board = []
    for _ in range(height):
        row = [0] * width
        board.append(row)
    return board

def random_state(width, height):
    state = dead_state(width, height)
    for y in range(height):
        for x in range(width):
            state[y][x] = random.randint(0, 1)
    return state

#“Pretty-print” the board to the terminal
def render(board_state):
    for row in board_state:
        for cell in row:
            if cell == 0:
                cell = " "    
            else:
                cell = "@"
            print(cell, end="")
        print()

a_random_state = random_state(20, 30)
render(a_random_state)











#Given a starting board state, calculate the next one

#Run the game forever





#Save interesting starting positions to files and add the ability to reload them into your Life
#Improve the User Interface
#Change the rules of Life