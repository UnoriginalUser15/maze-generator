import os
import random as rand
import time


def depth_first(matrix: list, animate: bool):

    start_y = rand.randint(1, (len(matrix) - 2))
    start_x = rand.randint(1, (len(matrix[0]) - 2))

    stack = [[start_y, start_x]]

    matrix[start_y][start_x] = 1
    

    current_x = start_x
    current_y = start_y

    # loop that continues until the whole maze is generated
    completed = False
    while completed == False:

        result = random_move(matrix, current_y, current_x)
        new_y: int = result[0]
        new_x: int = result[1]
        valid_move: bool = result[2]

        if valid_move == True:
            matrix[new_y][new_x] = 1

            current_y = new_y
            current_x = new_x
            
            stack.append([current_y, current_x])
        else:
            previous_tile = stack.pop()
            current_y = previous_tile[0]
            current_x = previous_tile[1]

        if animate == True:
            time.sleep(0.01)
            os.system("cls")
            print_matrix(matrix)

        if len(stack) == 0:
            completed = True

    return matrix


def random_move(matrix: list, current_y: int, current_x: int):
    """
    Selects a random move (if valid, if not valid then returns False)\n
    return new_y, new_x, valid_move
    """
    valid_move = False
    directions = ["u", "d", "l", "r"]

    new_y = current_y
    new_x = current_x
    
    for i in range(4):
        move = rand.choice(directions)
        directions.remove(move)

        
        # list used to check all the (relevant) adjacent tiles
        adj_tiles = []

        match move:
            case "u":
                # checks that a move isn't being made onto the top edge
                if current_y - 1 != 0:
                    adj_tiles.append(matrix[current_y - 1][current_x - 1]) # tile to west
                    adj_tiles.append(matrix[current_y - 2][current_x - 1]) # tile to north-west
                    adj_tiles.append(matrix[current_y - 2][current_x]) # tile to north
                    adj_tiles.append(matrix[current_y - 2][current_x + 1]) # tile to north-east
                    adj_tiles.append(matrix[current_y - 1][current_x + 1]) # tile to east
                    # moves tile up 1
                    if 1 not in adj_tiles:
                        new_y -= 1
                        valid_move = True

                        return new_y, new_x, valid_move
                
            case "d":
                # checks that a move isn't being made onto the bottom edge
                if current_y + 1 != len(matrix) - 1:
                    adj_tiles.append(matrix[current_y + 1][current_x - 1]) # tile to west
                    adj_tiles.append(matrix[current_y + 2][current_x - 1]) # tile to south-west
                    adj_tiles.append(matrix[current_y + 2][current_x]) # tile to south
                    adj_tiles.append(matrix[current_y + 2][current_x + 1]) # tile to south-east
                    adj_tiles.append(matrix[current_y + 1][current_x + 1]) # tile to east
                    # moves tile up 1
                    if 1 not in adj_tiles:
                        new_y += 1
                        valid_move = True

                        return new_y, new_x, valid_move

            case "l":
                # checks that a move isn't being made onto the left edge
                if current_x - 1 != 0:
                    adj_tiles.append(matrix[current_y][current_x - 2]) # tile to west
                    adj_tiles.append(matrix[current_y + 1][current_x - 2]) # tile to south-west
                    adj_tiles.append(matrix[current_y + 1][current_x - 1]) # tile to south
                    adj_tiles.append(matrix[current_y - 1][current_x - 2]) # tile to north-west
                    adj_tiles.append(matrix[current_y - 1][current_x - 1]) # tile to north
                    # moves tile up 1
                    if 1 not in adj_tiles:
                        new_x -= 1
                        valid_move = True

                        return new_y, new_x, valid_move

            case "r":
                # checks that no move is being made onto the right edge
                if current_x + 1 != len(matrix[0]) - 1:
                    adj_tiles.append(matrix[current_y][current_x + 2]) # tile to east
                    adj_tiles.append(matrix[current_y + 1][current_x + 2]) # tile to south-east
                    adj_tiles.append(matrix[current_y + 1][current_x + 1]) # tile to south
                    adj_tiles.append(matrix[current_y - 1][current_x - 2]) # tile to north-east
                    adj_tiles.append(matrix[current_y - 1][current_x + 1]) # tile to north
                    # moves tile up 1
                    if 1 not in adj_tiles:
                        new_x += 1
                        valid_move = True

                        return new_y, new_x, valid_move

        if len(directions) == 0:
            valid_move = False
            return new_y, new_x, valid_move

    valid_move = False
    return new_y, new_x, valid_move


def make_start_finish(matrix: list):
    # creates start
    for c in range(len(matrix[0])):
        if matrix[1][c] == 1:
            matrix[0][c] = 1

            break
    # creates finish
    for c in reversed(range(len(matrix[-1]))):
        if matrix[-2][c] == 1:
            matrix[-1][c] = 1

            break

    return matrix


def gen_zeros_matrix(width: int, height: int):
    """
    Generates a list that contains lists of 0s.\n
    width --> defines how large list of 0s is\n
    height --> defines how many lists of 0s are in the matrix
    """
    matrix = []
    # populates the matrix with lists of 0 based on defined w & h
    for i in range(height):
        matrix.append([0] * width)

    return matrix


def print_matrix(m: list):
    for r in matrix:
        row = ''.join(list(map(str, r)))
        row = row.replace("0", "\u2b1c")
        row = row.replace("1", "\u2b1b")
        print(row)


if __name__ == "__main__":
    width = int(input("w: "))
    height = int(input("h: "))

    animate = bool(int(input("animate?: ")))
    
    matrix = gen_zeros_matrix(width, height)

    matrix = depth_first(matrix, animate)

    matrix = make_start_finish(matrix)

    print("----------------- MAZE ------------------------")
    print_matrix(matrix)
