import random
import numpy as np

def check_move(board, row, col):
#check_move: to check if the use entered row and column values is already occupied.
#It takes board, row, col as parameters. Returns a boolean value
#If the board[row,col] is occupied returns true else returns false.

 if (board[row, col] == 0):
     return True
 else:
     return False
def apply_move(board, turn, row, col, rot):
    # apply_move: to apply a certain move to the game
    # It takes board, turn, row, col, rot as parameters.
    # Returns the board after applying the move based on the passed arguments.
 board[row, col] = turn               # Store the player number at the specified row and col
    # If elif block for rotating the board.
    # Based on the rot value it slices the appropriate quadrant from the board and rotates it.

 if rot == 1:
     board[0:3, 3:6] = np.rot90((board[0:3, 3:6]), 3)
 elif rot == 3:
     board[3:6, 3:6] = np.rot90((board[3:6, 3:6]), 3)
 elif rot == 5:
     board[3:6, 0:3] = np.rot90((board[3:6, 0:3]), 3)
 elif rot == 7:
     board[0:3, 0:3] = np.rot90((board[0:3, 0:3]), 3)

 elif rot == 2:
     board[0:3, 3:6] = np.rot90((board[0:3, 3:6]))
 elif rot == 4:
     board[3:6, 3:6] = np.rot90((board[3:6, 3:6]))
 elif rot == 6:
     board[3:6, 0:3] = np.rot90((board[3:6, 0:3]))
 elif rot == 8:
     board[0:3, 0:3] = np.rot90((board[0:3, 0:3]))
 return board
def rot_val():
    # It gives the user a choice to choose the quadrant and rotation sense (clock or anticlockwise). It returns the appropriate rot value.
    # In case of invalid input, makes the user re-enter the the values for the quadrant and rotation sense.
    #Rotations are based off of the project sheet provided.
 quad = input("Enter the quadrant no, top right is 1, top left is 2, bottom left is 3, bottom right is 4")
 while True:
     if quad.isdigit() and 1 <= int(quad) <= 4:
         CA = input("Enter the rotation(1 for clockwise)(2 for anticlockwise)")
         while True:
             if CA.isdigit() and (int(CA) == 1 or int(CA) == 2):
                 if int(quad) == 1 and int(CA) == 1:
                     return 1
                 elif int(quad) == 1 and int(CA) == 2:
                     return 2
                 elif int(quad) == 2 and int(CA) == 1:
                     return 7
                 elif int(quad) == 2 and int(CA) == 2:
                     return 8
                 elif int(quad) == 3 and int(CA) == 1:
                     return 5
                 elif int(quad) == 3 and int(CA) == 2:
                     return 6
                 elif int(quad) == 4 and int(CA) == 1:
                     return 3
                 elif int(quad) == 4 and int(CA) == 2:
                     return 4
             else:
                 print("invalid input.")
                 CA = input("Enter the rotation number(1 for clockwise)(2 for anticlockwise)")
     else:
         print("invalid input.")
         quad = input("Enter the quadrant no, top right is 1, top left is 2, bottom left is 3, bottom right is 4")
def quad_rot(n):
    #takes both computer and player move, and returns quadrant and rotation to for user friendliness.
    #parameter of rotation value from 1-8 as specified in project sheet, returns a string to be printed to user to read.
    if n ==1:
        return "quadrant 1, clockwise"
    elif n==2:
        return "quadrant 1, anti-clockwise"
    elif n==7:
        return "quadrant 2, clockwise"
    elif n==8:
        return "quadrant 2, anti-clockwise"
    elif n==5:
        return "quadrant 3, clockwise"
    elif n==6:
        return "quadrant 3, anti-clockwise"
    elif n==3:
        return "quadrant 4, clockwise"
    elif n==4:
        return "quadrant 4, anti-clockwise"
def checkvictory_situation_1(board, n):  # winning situation 1
 if board[0, 0] == n and board[1, 1] == n and board[2, 2] == n and board[3, 3] == n and board[4, 4] == n:
     return True
 else:
     return False


def checkvictory_situation_2(board, n):  # winning situation 2
 if board[0, 1] == n and board[1, 1] == n and board[2, 1] == n and board[3, 1] == n and board[4, 1] == n:
     return True
 else:
     return False


def checkvictory_situation_3(board, n):  # winning situation 3
 if board[0, 0] == n and board[1, 0] == n and board[2, 0] == n and board[3, 0] == n and board[4, 0] == n:
     return True
 else:
     return False


def checkvictory_situation_4(board, n):  # winning situation 4
 if board[0, 2] == n and board[1, 2] == n and board[2, 2] == n and board[3, 2] == n and board[4, 2] == n:
     return True


def checkvictory_situation_5(board, n):  # winning situation 5
 if board[1, 0] == n and board[2, 1] == n and board[3, 2] == n and board[4, 3] == n and board[5, 4] == n:
     return True
 else:
     return False

#all winning situations are permutations of these 5 above situations and can be achived by a combination of rotating and flipping one of the 5.


def checkvictory(board,
              n):  # checking win for all situations by checking if the board is any permutation of the winning situations
 board_check = np.zeros((6, 6))
 for i in range(0, 6):
     for j in range(0, 6):
         board_check[i][j] = board[i][j]
 for i in range(4):  # checking for different rotations
     board_check = np.rot90(board_check)
     if checkvictory_situation_1(board_check, n) or checkvictory_situation_2(board_check,
                                                                             n) or checkvictory_situation_3(
             board_check, n) or checkvictory_situation_4(board_check, n) or checkvictory_situation_5(board_check, n):
         return True
 board_check = np.fliplr(board_check)
 for i in range(4):  # checking for rotations after flipping the board
     board_check = np.rot90(board_check)
     if checkvictory_situation_2(board_check, n) or checkvictory_situation_3(board_check,
                                                                             n) or checkvictory_situation_4(
             board_check, n):
         return True
 return False


def checkvictory_final(board, player_1, player_2):  # checks if it's a draw and which player wins if either wins for a given board
 if checkvictory(board, player_1) and checkvictory(board, player_2):  # both win so it's a draw
     return 3
 elif checkvictory(board, player_1):  # only player 1 wins
     return 1
 elif checkvictory(board, player_2):  # only player 2 wins
     return 2
 else:
     return 0    # nobody wins
 

def check_victory(board, turn, rot):  #checks victory before rotation by undoing the rotation, uses checkvictory_final to determine whether either of the players are winning or if it's a draw or neither
 board_rot = np.zeros((6, 6))
 for i in range(0, 6):  #dummy board to undo rotation
     for j in range(0, 6):
         board_rot[i][j] = board[i][j]
 if rot == 2:
     board_rot[0:3, 3:6] = np.rot90((board_rot[0:3, 3:6]), 3)
 elif rot == 4:
     board_rot[3:6, 3:6] = np.rot90((board_rot[3:6, 3:6]), 3)
 elif rot == 6:
     board_rot[3:6, 0:3] = np.rot90((board_rot[3:6, 0:3]), 3)
 elif rot == 8:
     board_rot[0:3, 0:3] = np.rot90((board_rot[0:3, 0:3]), 3)

 elif rot == 1:
     board_rot[0:3, 3:6] = np.rot90((board_rot[0:3, 3:6]))
 elif rot == 3:
     board_rot[3:6, 3:6] = np.rot90((board_rot[3:6, 3:6]))
 elif rot == 5:
     board_rot[3:6, 0:3] = np.rot90((board_rot[3:6, 0:3]))
 elif rot == 7:
     board_rot[0:3, 0:3] = np.rot90((board_rot[0:3, 0:3]))   #rotation opposite to original rotation values (swap 1 and 2, 3 and 4, and so on)

 if checkvictory_final(board_rot, 1, 2) == 0:   #checking victory or draw or none for board before rotation. If nobody wins, moves on to checking after rotation. If somebody wins skips to the end of the conditional statements
     if checkvictory_final(board, 1, 2) != 0:   #checking victory or draw or none for board after rotation. If somebody wins or is a draw,
                    return checkvictory_final(board, 1, 2)    #returns 1,2, or 3 depending on winner or if it's a draw

 return checkvictory_final(board_rot, 1, 2)   #Returns 1,2, or 3 depending on winner or if it's a draw. If nobody wins both before and after undoing rotation returns 0.


def computer_level_1(board):
    #creates 288 possible moves, then selects one random move, then checks if move is applicable, if not applicable chooses another random move
    #implements recursion
    #Parameters: board and returns the move after check
 list_possible_moves = [[i, j, k] for i in range(0, 6) for j in range(0, 6) for k in range(1, 9)]     #List comprehension to store all the 288 moves
 move = random.choice(list_possible_moves)                                                            #Selects random moves
 if check_move(board, move[0], move[1]) == True:                                                      #Checks for the applicable move
     return move
 else:
     return computer_level_1(board)                                                                   #Calls the function again if the move is invalid

def check_win(board):   #computer looks for a winning move
  list_possible_moves = [[i, j, k] for i in range(0, 6) for j in range(0, 6) for k in range(1, 9)]
  for comp_move in list_possible_moves:   #checking all possible computer moves
      board_temp = np.zeros((6, 6))
      for i in range(0, 6):
          for j in range(0, 6):
              board_temp[i][j] = board[i][j]    #copies board to apply move and check victory
      if check_move(board_temp, comp_move[0], comp_move[1]):   #makes sure move is valid by eliminating invalid moves
          apply_move(board_temp, 2, comp_move[0], comp_move[1], comp_move[2])   #applies move to copy of the board
          if check_victory(board_temp, 2, comp_move[2]) == 2:   #computer wins
              return [True,comp_move]   #used list to return 2 values, so that computer_level_1(board)[0] returns either true or false and also returns comp_move if it finds a winning move
  return [False]   #computer doesn't find any winning move

def avoid_loss_and_draw(board):   #computer goes through all the possible human move and tries to avoid losses and draws
  list_possible_moves = [[i, j, k] for i in range(0, 6) for j in range(0, 6) for k in range(1, 9)]
  for human_move in list_possible_moves:   #checking all possible human moves
      board_temp = np.zeros((6, 6))      
      for i in range(0, 6):
          for j in range(0, 6):
              board_temp[i][j] = board[i][j]    #copies board to apply move and check victory
      if check_move(board_temp,human_move[0],human_move[1]):    #makes sure move is valid by eliminating invalid moves
          apply_move(board_temp,1,human_move[0],human_move[1],human_move[2])    #applies move to copy of the board
          if check_victory(board_temp,1,human_move[2])==1 or check_victory(board_temp,1,human_move[2])==3:    #if computer loses or draws returns false
              return False
      else: 
          continue    #if the computer doesn't lose or draw for that one move, the loop is iterated till all the moves in the list_possible_moves are exhausted
  return True    #if no move is found such that the computer loses or draws, returns true


def computer_level_2(board):
  move=check_win(board)   #move is [True,comp_move(winning move)] if computer finds a winning move, and is [False] if it didn't
  if move[0]:   #True when computer finds winning move
      return move[1]   #returns the winning move
  else:
      list_possible_moves = [[i, j, k] for i in range(0, 6) for j in range(0, 6) for k in range(1, 9)]
      for comp_move in list_possible_moves:    #for every possible computer move
          board_temp = np.zeros((6, 6))
          for i in range(0, 6):
              for j in range(0, 6):   
                  board_temp[i][j] = board[i][j]    #copies board
          if check_move(board_temp, comp_move[0], comp_move[1]):    #makes sure move is valid
              apply_move(board_temp, 2, comp_move[0], comp_move[1], comp_move[2])    #applies move on copy board
              if avoid_loss_and_draw(board_temp):    #checks if the human player can win after computer makes the move returns true if human has no move that is winning for them or draws
                  return comp_move   #returns the computer move
              else:    #human has a winning move
                  continue    #continues to iterate till computer finds a move to block the human from winning or drawing
  return(computer_level_1(board))    #computer cannot find a move that is winning and cannot find a move that isn't losing or drawing, so gives up and makes a random move


def computer_move(board,turn,level):
    # if facing computer, it selects the level based on the user input, 1 or 2.
    #parameters are board,turn,level
    #returns computer_level_1(board), or computer_level_2(board)
 if level == 1:
     return computer_level_1(board)
 elif level ==2:
     return computer_level_2(board)

def menu():

 while True:
     #initialization of variables.
     #play is negative 1, as user input 0 = against friend, user input 1= level 1 computer, user input 2= level 2 computer
     play=-1
     i = 1 #turn counter outside loop, as player might want to replay the game.
     board = np.zeros((6, 6)) # initialize board
     #Take the user's choice to play against a friend ,comp level 1 or 2
     play=int(input("0 to play against friend, 1 to play vs level 1 computer, 2 to play vs level 2 computer, 3 to quit"))
     #if elif correspond to vs friend or computer
     #else corresponds to invalid input eg. string, 4 etc.
     if play == 0:
         print("coin toss")# determines which player goes first via random choice.
         turn = random.choice([1, 2])
         print("The first player is :", turn)

         # input the row and column values from the user and rotation
         print(board)

         while True:
             # The code for checking the validity of the row and column values entered by the user.
             # Makes the user re-enter values if invalid.
             row = input("Enter the row number(0,5)")
             # check input for row
             while True:
                 if row.isdigit() or row.isdecimal():
                     if 0 <= int(row) <= 5:
                         break
                     else:
                         print("invalid input.")
                         row = input("Enter the row number(0,5)")
                 else:
                     print("invalid input")
                     row = input("Enter the row number(0,5)")

             col = input("Enter the column number(0,5)")# column values
             while True:
                 if col.isdigit():
                     if 0 <= int(col) <= 5:
                         break
                     else:
                         print("invalid input.")
                         col = input("Enter the column number(0,5)")
                 else:
                     print("invalid input")
                     col = input("Enter the column number(0,5)")
             row = int(row)
             col = int(col)
             if (check_move(board, row, col) == True):#checks if bead already present, returns invalid move if bead present
                 rot = rot_val()# calls rot val function for user friendliness instead of user memorizing 1-8, user can select quadrant and clockwise.anticlockwise
                 apply_move(board, turn, row, col, rot)# applies user move if the user's input is valid.
                 print("player",turn,"'s move:(", row,")(", col,")(", quad_rot(rot),")")#prints user's move for user friendliness
                 if check_victory(board, turn, rot) == 1:#checks if player 1 wins, and out put player 1 victory
                     print("Player 1 wins!")
                     break#exits the current game and asks if the user wants to play again
                 elif check_victory(board, turn, rot) == 2:#checks if player 2 wins, and out put player 2 victory
                     print("Player 2 wins!")
                     break#exits the current game and asks if the user wants to play again
                 elif check_victory(board, turn, rot) == 3:#if both players win, its a draw
                     print("It's a draw!")
                     break#exits the current game and asks if the user wants to play again
                 elif 0 not in board:#if board is full, and no one wins, print draw
                     print("It's a draw!")
                     break#exits the current game and asks if the user wants to play again
                 if turn == 1:#changes turn from player 1 to 2
                     turn = 2
                     print("player 2's turn")#prints player 2's turn
                 else:
                     turn = 1#changes turn from player 2 to 1
                     print("player 1's turn")#print player 1's turn
             else:
                 print("Invalid move, bead already present")#else condition for check move, if check move = false
             print(board)#prints board for user to see which available moves are there.
         print("Game Over. Thank you for playing.")#prints game over, once either player wins or draws
     elif play == 1:#level 1 difficulty
         # input the row and column values from the user and rotation
         print(board)
         print("Player 1(human) goes first")
         turn=1
         while True:
             row = input("Enter the row number(0,5)")
             # check input for row
             while True:
                 if row.isdigit() or row.isdecimal():
                     if 0 <= int(row) <= 5:
                         break
                     else:
                         print("invalid input.")
                         row = input("Enter the row number(0,5)")
                 else:
                     print("invalid input")
                     row = input("Enter the row number(0,5)")

             col = input("Enter the column number(0,5)")#check input for column
             while True:
                 if col.isdigit():
                     if 0 <= int(col) <= 5:
                         break
                     else:
                         print("invalid input.")
                         col = input("Enter the column number(0,5)")
                 else:
                     print("invalid input")
                     col = input("Enter the column number(0,5)")
             row=int(row)
             col=int(col)
             if (check_move(board, row, col) == True):# checks if player move is valid
                 rot = rot_val()#asks the user to key in quadrant and clockwise anticlockwise.
                 apply_move(board, turn, row, col, rot)
                 print("Your move:(", row, ")(", col, ")(", quad_rot(rot), ")") #prints player move, as its only player vs computer
                 print(board)
                 if check_victory(board, turn, rot) == 1:
                     print("You won!")
                     break
                 elif check_victory(board, turn, rot) == 2:
                     print("Computer wins!")
                     break
                 elif check_victory(board, turn, rot) == 3:
                     print("It's a draw!")
                     break
                 elif 0 not in board:
                     print("It's a draw!")
                     break
                 elif turn == 1:#elif block processes computer level 1 move
                     turn = 2   #computer's turn
                     level=play #assignment user's input into computer_move(parameter of level)
                     move=computer_move(board,turn,level)#calls function computer_move() and assigns it to move
                     print("computer move:", "(",move[0],")(", move[1],")(", quad_rot(move[2]),")" )#prints computer move for user friendliness
                     apply_move(board, turn, move[0], move[1], move[2])#applies computer_move to board
                     if check_victory(board, turn, rot) == 1:#if and elif block checks for either computer or player victory after computer moved
                         print("You won!")
                         break
                     elif check_victory(board, turn, rot) == 2:
                         print("Computer wins!")
                         break
                     elif check_victory(board, turn, rot) == 3:
                         print("It's a draw!")
                         break
                     turn=1 #changes turn from computer back to player after computer moved
                     i=i+2# simple turn counter for player to keep check of what turn it is turn 3 = 3 beads placed on the board.
                     print("turn", i)
             else:# tells the player that invalid move has been made after check_move= false
                 print("Invalid move, bead already present")
             print(board)#prints board to remind the user which bead has been placed
         print("Game Over. Thank you for playing.")

     elif play == 2:# level 2 difficulty
         print("Player 1(human) goes first")
         turn=1 #makes the player go first
         # input the row and column values from the user and rotation
         print(board)

         while True:
             row = input("Enter the row number(0,5)")
             # check input for row
             while True:
                 if row.isdigit() or row.isdecimal():
                     if 0 <= int(row) <= 5:
                         break
                     else:
                         print("invalid input.")
                         row = input("Enter the row number(0,5)")
                 else:
                     print("invalid input")
                     row = input("Enter the row number(0,5)")

             col = input("Enter the column number(0,5)")
            # check input for column
             while True:
                 if col.isdigit():
                     if 0 <= int(col) <= 5:
                         break
                     else:
                         print("invalid input.")
                         col = input("Enter the column number(0,5)")
                 else:
                     print("invalid input")
                     col = input("Enter the column number(0,5)")
             row = int(row)
             col = int(col)
            #most the functionality below are exaclty the same as computer level 1
             if (check_move(board, row, col) == True):
                 rot = rot_val()
                 apply_move(board, turn, row, col, rot)
                 print("Your move:(", row, ")(", col, ")(", quad_rot(rot), ")")
                 print(board)
                 if check_victory(board, turn, rot) == 1:
                     print("You won!")
                     break
                 elif check_victory(board, turn, rot) == 2:
                     print("Computer wins!")
                     break
                 elif check_victory(board, turn, rot) == 3:
                     print("It's a draw!")
                     break
                 elif 0 not in board:
                     print("It's a draw!")
                     break
                 elif turn == 1:
                     turn = 2
                     level=play # as play =2, it processes computer_level_2
                     print("computer is thinking...")#added computer is thinking because player thought that the program hanged, but its still running, computer level 1 is fast enough that it doesn't matter
                     move=computer_move(board,turn,level)#computer level 2
                     print("computer move:", "(",move[0],")(", move[1],")(", quad_rot(move[2]),")" )
                     apply_move(board, turn, move[0], move[1], move[2])
                     if check_victory(board, turn, move[2]) == 1:
                         print("You won!")
                         break
                     elif check_victory(board, turn, move[2]) == 2:
                         print("Computer wins!")
                         break
                     elif check_victory(board, turn, move[2]) == 3:
                         print("It's a draw!")
                         break
                     turn=1

                     i=i+2
                     print("turn", i)
             else:
                 print("Invalid move, bead already present")
             print(board)
         print("Game Over. Thank you for playing.")


     elif play == 3:# if player stops the game after completing the game or at the start
         print("You have chosen to stop the game")
         break
     else:# if user keys in an invalid input instead of 0 to vs friend, 1 to vs level 1 computer, 2 to vs level 2 computer
         print("invalid input, please enter 1, 2 or 3")

menu() #initializes the entire game under menu
#thank you for this, you have come to the end of the code.
