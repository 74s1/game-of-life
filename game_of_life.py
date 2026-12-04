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
    print(state)
    
random_state(5,5)

#Build a data structure to store the board state

#“Pretty-print” the board to the terminal

#Given a starting board state, calculate the next one

#Run the game forever



#Save interesting starting positions to files and add the ability to reload them into your Life
#Improve the User Interface
#Change the rules of Life