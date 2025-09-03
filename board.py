INITIAL_GAME_BOARD = ['1', '2', '3', '4', '5', '6', '7', '8', '9']

class Board:
  """ A tic-tac-toe game board"""
  def __init__(self):
    self.game_board = INITIAL_GAME_BOARD # The game board in progress
    self.empty_cell_in_board = ['1', '2', '3', '4', '5', '6', '7', '8', '9'] # Empty cell

  def print_board(self):
    """
    prints the current Tic-Tac-Toe board using '|' and '_' symbols
    """

    print(f" {self.game_board[0]} | {self.game_board[1]} | {self.game_board[2]} ")
    print("___|___|___")
    print(f" {self.game_board[3]} | {self.game_board[4]} | {self.game_board[5]} ")
    print("___|___|___")
    print(f" {self.game_board[6]} | {self.game_board[7]} | {self.game_board[8]} ")
    print("   |   |   ")

