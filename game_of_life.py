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

#Given a starting board state, calculate the next one
#def next_board_state(board_state):
    
        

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

state = [
    [0, 1, 0],
    [1, 0, 1],
    [0, 1, 0]
]

print(count_alive_neighbors(state, 1, 1))
print(count_alive_neighbors(state, 0, 0))
print(count_alive_neighbors(state, 0, 1))







#Run the game forever





#Save interesting starting positions to files and add the ability to reload them into your Life
#Improve the User Interface
#Change the rules of Life