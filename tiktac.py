
from IPython.display import clear_output
import random

#board=['#','1','2','3','4','5','6','7','8','9']
def display_board(board):  #this function is used to create userinteractive tiktac board
    
    clear_output()
    
    print('   |   |')
    print(' ' + board[9] + ' | ' + board[8] + ' | ' + board[7])
    print('   |   |')
    print('-----------')
    print('   |   |')
    print(' ' + board[6] + ' | ' + board[5] + ' | ' + board[4])
    print('   |   |')
    print('-----------')
    print('   |   |')
    print(' ' + board[1] + ' | ' + board[2] + ' | ' + board[3])
    print('   |   |')
   
   
def userInput(): #this function is used to get the player input
    marker=''
    
    while not (marker == 'X' or marker == 'O'):
        marker = input('Player 1: choose X or O? ').upper()
    if marker=='X':
        return ('X','O')
    else:
        return ('O','X')
    
def board_filling(board,marker,position): #this function is used to set the board with respective value 
    board[position]=marker

 

def win_check(board, mark):
    return (
        (board[7] == mark and board[8] == mark and board[9] == mark) or  # across the top
        (board[4] == mark and board[5] == mark and board[6] == mark) or  # across the middle
        (board[1] == mark and board[2] == mark and board[3] == mark) or  # across the bottom
        (board[7] == mark and board[5] == mark and board[1] == mark) or  # down the left side
        (board[8] == mark and board[5] == mark and board[2] == mark) or  # down the middle
        (board[9] == mark and board[5] == mark and board[3] == mark) or  # down the right side
        (board[7] == mark and board[4] == mark and board[3] == mark) or  # diagonal
        (board[9] == mark and board[6] == mark and board[1] == mark)     # diagonal
    )

def who_chose_first():
    if random.randint(0,1):
        return 'Player 2'
    else:
        return  'Player 1'
    
def space_check(board,position):
    return board[position]==' '

def full_board_check(board):
    for i in range(1,10):
        if space_check(board,i): 
            return False
    return True

def Player_choice(board):
    position=0
    while position not in [1,2,3,4,5,6,7,8,9] or not space_check(board,position):
        position=int(input("Choose the postition between 1/9"))

    return position

def user_permision():
    return input("Do you want to play Y/N").upper().startswith('Y')


print("===================================")
print("WelCome to Tic Tac Toe..!")

while True:

    the_board=[' ']*10
    Player1,Player2=userInput()
    strt=who_chose_first()
    print(strt,"Will go First.. All the best..!")
    play_game=input("Are you ready to Play enter Yes or No")
    if play_game.upper()[0]=='Y':
        gameOn=True
    else:
        gameOn=False
        break

    while gameOn:
        if strt=='Player 1':

            display_board(the_board)
            position=Player_choice(the_board)
            board_filling(the_board,Player1,position)

            if win_check(the_board,Player1):
                display_board(the_board)
                print("Congts Player 1 won the game!")
                gameOn=False
            else:
                if full_board_check(the_board):
                    display_board(the_board)
                    print("game is  draw ")
                    break
                else:
                    strt='Player 2'
        else:
            display_board(the_board)
            position=Player_choice(the_board)
            board_filling(the_board,Player2,position)

            if win_check(the_board,Player2):
                display_board(the_board)
                print("Congts Player 1 won tthe game!")
                gameOn=False
            else:
                if full_board_check(the_board):

                    display_board(the_board)
                    print("game is  draw ")
                    break
                else:
                    strt='Player 1'
    if not user_permision():
        break 






