
board = [[1, 2, 3],
         [4, 5, 6],
         [7, 8, 9]]


def displayBoard():
    for i in range(0, 3):
        print("+-------+-------+-------+")
        print("|       |       |       |")

        for j in range(0, 3):
            print("|   ", board[i][j], sep="", end="   ")
        print("|")

        print("|       |       |       |")

    print("+-------+-------+-------+")


displayBoard()
