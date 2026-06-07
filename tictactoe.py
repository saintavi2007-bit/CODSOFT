import random

board = [" " for _ in range(9)]

def print_board(board):
    print(f"\n {board[0]} | {board[1]} | {board[2]}")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]}\n")

def check_winner(board, player):
    wins = [(0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)]
    return any(board[a]==board[b]==board[c]==player for a,b,c in wins)

def is_full(board):
    return " " not in board

def ai_move(board):
    empty = [i for i in range(9) if board[i] == " "]
    board[random.choice(empty)] = "O"

def play():
    print("Tic-Tac-Toe! Nee X, AI O")
    print_board(board)
    while True:
        move = int(input("Unoda move (1-9): ")) - 1
        if board[move] != " ":
            print("Already filled! Try again.")
            continue
        board[move] = "X"
        print_board(board)
        if check_winner(board, "X"):
            print("Nee Jittitta! 🎉🏆")
            break
        if is_full(board):
            print("Draw!")
            break
        ai_move(board)
        print_board(board)
        if check_winner(board, "O"):
            print("AI Jittuchu! 😄")
            break
        if is_full(board):
            print("Draw!")
            break

play()