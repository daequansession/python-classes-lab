# STEP 1 Game state and intialize game state
class Game:
    def __init__(self):
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
  'a1': None, 'b1': None, 'c1': None,
  'a2': None, 'b2': None, 'c2': None,
  'a3': None, 'b3': None, 'c3': None,
}

# STEP 2 Playing Game
    def play_game(self):
        print("Welcome")
        self.print_board()   
    
# STEP 3 Render
    def print_board(self):
      b = self.board
      print(f"""
        A   B   C
    1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
    2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
    3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
  """)

    def print_message(self):
        if self.tie:
            print("Tie")
        elif self.winner:
            print(f"{self.winner} wins the game!")
            
        else:
            print(f"Its player {self.turn}'s turn!")     
            
    ## If there is a tie: print("Tie game!")
    ## If there is a winner: print(f"{self.winner} wins the game!")
    ## Otherwise: print(f"It's player {self.turn}'s turn!")
    def render(self):
        self.print_board()
        self.print_message()

#STEP 4 
    def get_move(self):
        while True:
            move = input(f"Enter a valid movie (example: A1): ").lower()
                    
    # prompt user for input
            if move in self.board:
                #Board unnoccupied/occupied
                if self.board[move] is None:
                    # Update if valid and break loop
                    self.board[move] = self.turn
                    break
                
                else:
                    print("Invalid")
                    
#STEP 5
    def check_for_winner(self):
        #Row
        if self.board['a1'] and (self.board['a1'] == self.board['b1'] == self.board['c1']):
           self.winner = self.turn
        elif self.board['a2'] and (self.board['a2'] == self.board['b2'] == self.board['c2']):
             self.winner = self.turn
        elif self.board['a3'] and (self.board['a3'] == self.board['b3'] == self.board['c3']):
             self.winner = self.turn
            
        #Colum
        elif self.board['a1'] and (self.board['a1'] == self.board['a2'] == self.board['a3']):
            self.winner = self.turn
        elif self.board['b1'] and (self.board['b1'] == self.board['b2'] == self.board['b3']):
             self.winner = self.turn
        elif self.board['c1'] and (self.board['c1'] == self.board['c2'] == self.board['c3']):
             self.winner = self.turn
        #Diagonals
        elif self.board['a1'] and (self.board['a1'] == self.board['b2'] == self.board['c3']):
             self.winner = self.turn
        elif self.board['c1'] and (self.board['c1'] == self.board['b2'] == self.board['a3']):
             self.winner = self.turn
        

    def check_for_tie(self):
        board_is_full = all(value is not None for value in self.board.values())
        
        # Tie
        if board_is_full and not self.winner:
            self.tie = True
            
    # Turns
    def switch_turn(self):
        if self.turn == 'X':
            self.turn = 'O'
        else:
            self.turn = 'X'


game_instance = Game() 
game_instance.play_game()
         