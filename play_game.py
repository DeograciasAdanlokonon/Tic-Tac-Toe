from board import Board
import random

class PlayGame:
  """A round of Tic-Tac-Toe game"""
  def __init__(self):
    self.board = Board()
    self.score_player = 0
    self.score_computer = 0
    self.start_input = ""
    self.play = True

  def run_game(self):
    """Initialization of the game"""

    if self.board.empty_cell_in_board == []:
      self.play = False

    print("WELCOME TO MY TIC-TAC-TOE GAME\n You are X and the computer O\n")
    self.start_input = input('Start Game(Y/N): ')

    while self.play:
      
      if self.start_input.lower() == "y":
        self.player_turn()
      elif self.start_input.lower() == "n":
        self.play = False
        print("See you next time then!")
      else: 
       print("Wrong choice! Please restart")
       self.run_game()

  def player_turn(self):
    """
    Player turn
    """
    self.board.print_board() # print the current board game for the user
    self.computer_turn() # let the computer play first
    self.player_turn_process() # player turn process

  def player_turn_process(self):
    """
    Lets player play, updates game board and empty cell in game board
    """
    empty_cell = self.board.empty_cell_in_board # get the current empty cell in game board
    player = input(f"Is your turn! Choose a number from this list {empty_cell}: ")

    if player in empty_cell: # check if user input is in the empty list
      self.board.game_board[int(player) - 1] = "X" # update game_board list
      self.board.empty_cell_in_board.pop(self.board.empty_cell_in_board.index(player)) # update empty cell list
      self.check_win()
    else:
      print("Wrong choice! Is not in the list")
      self.player_turn_process()
  
  def computer_turn(self):
    """
    Let computer play, and update game board and empty cell
    """
    empty_cell = self.board.empty_cell_in_board
    
    if empty_cell != self.board.game_board and empty_cell != []:
      computer_choice = random.choice(empty_cell) # computer makes a random choice
      self.board.game_board[int(computer_choice) - 1] = "O" # update game_board
      self.board.empty_cell_in_board.pop(self.board.empty_cell_in_board.index(computer_choice)) # upadet empty cell list
      print(f"Computer has played: {computer_choice}")
      self.board.print_board()
      self.check_win()
      

  def check_win(self):
    """
    Checks if a winning condition is met and prints the current score.
    Winning condition is met when one of the following series has the same player's letter

    (1 2 3), (4 5 6), (7 8 9), (1 4 7), (2 5 8), (3 6 9)
    """
    game_board = self.board.game_board

    if (game_board[0] == game_board[1] ==game_board[2] == "X") or(game_board[3] == game_board[4] ==game_board[5] == "X") or (game_board[6] == game_board[7] ==game_board[8] == "X") or (game_board[0] == game_board[3] ==game_board[6] == "X") or (game_board[1] == game_board[4] ==game_board[7] == "X") or (game_board[2] == game_board[5] ==game_board[8] == "X"):
      self.board.print_board() # print the board for the user
      self.score_player += 1 # update player score
      self.print_score() # print current score
    elif (game_board[0] == game_board[1] ==game_board[2] == "O") or(game_board[3] == game_board[4] ==game_board[5] == "O") or (game_board[6] == game_board[7] ==game_board[8] == "O") or (game_board[0] == game_board[3] ==game_board[6] == "O") or (game_board[1] == game_board[4] ==game_board[7] == "O") or (game_board[2] == game_board[5] ==game_board[8] == "O"):
      self.board.print_board() # print the board for the user
      self.score_computer += 1 # update computer score
    elif self.board.empty_cell_in_board == []:
      self.board.print_board() # print the board for the user
      print("Drawn Game")
      self.print_score() # print current score

  def print_score(self):
    print("\nCURRENT SCORE")
    print(f"Score player: {self.score_player} __ {self.score_computer} :Score Computer")

    # Reinitialize game board
    self.start_input = input('\nRestart Game(Y/N): ')
    self.board.game_board = ['1', '2', '3', '4', '5', '6', '7', '8', '9'] 
    self.board.empty_cell_in_board = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
