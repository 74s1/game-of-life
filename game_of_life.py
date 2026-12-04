#Build a data structure to store the board state
import random
import time
import subprocess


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

#Given a starting board state, calculate the next one

def count_alive_neighbors(state, y, x):
    counter = 0
    height = len(state)
    width = len(state[0])
    for dy in range(-1, 2):
        for dx in range(-1, 2):
            if dy == 0 and dx == 0:
                continue
            neighbor_y = y + dy
            neighbor_x = x + dx
            if neighbor_x < 0 or neighbor_y < 0:
                continue
            if neighbor_x >= width or neighbor_y >= height:
                continue
            if state[neighbor_y][neighbor_x] == 1:
                counter += 1      
    return counter    


def next_board_state(state):
    height = len(state)
    width = len(state[0])
    new_state = dead_state(width, height)
    for y in range(height):
        for x in range(width):
            current_cell = state[y][x]
            alive_neighbors = count_alive_neighbors(state, y, x)
            if current_cell == 1 and 2 <= alive_neighbors <= 3:
                new_state[y][x] = 1
            elif current_cell == 0 and alive_neighbors == 3:
                new_state[y][x] = 1
    return new_state

def get_dimensions():
    while True:
        try:
            width = int(input("Enter width: "))
            if not 0 < width <= 100:
                print("Error")
                continue
            height = int(input("Enter height: "))
            if not 0 < height <= 100:
                print("Error")
                continue
            return width, height
        except ValueError:
            print("Please enter a whole number.")
    
    # Return both values

width, height = get_dimensions()
state = random_state(width, height)

#Run the game forever

while True:
    subprocess.run("cls", shell=True)
    render(state)
    state = next_board_state(state)
    time.sleep(0.5)




#Save interesting starting positions to files and add the ability to reload them into your Life
#Improve the User Interface
#Change the rules of Life