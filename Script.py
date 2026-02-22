import math

class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.field_values = [3, 2, 3, 
                             2, 4, 2, 
                             3, 2, 3]

    def print_board(self):
        for row in [self.board[i*3:(i+1)*3] for i in range(3)]:
            print('| ' + ' | '.join(row) + ' |') #print 3x3 board

    def available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == ' ']

    def make_move(self, square, letter):
        if self.board[square] == ' ': #Check for available square
            self.board[square] = letter
            return True
        return False

    def check_winner(self, letter):
        # Rows, Columns, and Diagonals
        win_cond = [[0,1,2], [3,4,5], [6,7,8], [0,3,6], [1,4,7], [2,5,8], [0,4,8], [2,4,6]]
        return any(all(self.board[i] == letter for i in cond) for cond in win_cond)

    def evaluate(self):
        score = 0
        for i in range(9):
            if self.board[i] == 'X':
                score += self.field_values[i]
            elif self.board[i] == 'O':
                score -= self.field_values[i]
        return score

    def minimax(self, depth, alpha, beta, is_maximizing, use_pruning=True):
        if self.check_winner('X'): return 100 + depth
        if self.check_winner('O'): return -100 - depth
        if not self.available_moves() or depth == 0:
            return self.evaluate()

        if is_maximizing:
            max_eval = -math.inf
            for move in self.available_moves():
                self.board[move] = 'X'
                eval = self.minimax(depth - 1, alpha, beta, False, use_pruning)
                self.board[move] = ' '
                max_eval = max(max_eval, eval)
                if use_pruning:
                    alpha = max(alpha, eval)
                    if beta <= alpha: break
            return max_eval
        else:
            min_eval = math.inf
            for move in self.available_moves():
                self.board[move] = 'O'
                eval = self.minimax(depth - 1, alpha, beta, True, use_pruning)
                self.board[move] = ' '
                min_eval = min(min_eval, eval)
                if use_pruning:
                    beta = min(beta, eval)
                    if beta <= alpha: break
            return min_eval

    def get_best_move(self, letter, depth, use_pruning):
        best_val = -math.inf if letter == 'X' else math.inf
        best_move = None
        
        for move in self.available_moves():
            self.board[move] = letter
            move_val = self.minimax(depth, -math.inf, math.inf, letter == 'O', use_pruning)
            self.board[move] = ' '
            
            if (letter == 'X' and move_val > best_val) or (letter == 'O' and move_val < best_val):
                best_val = move_val
                best_move = move
        return best_move

def play_game():
    game = TicTacToe()
    print("Welcome to Tic-Tac-Toe!")
    user_piece = input("Pick your side (X or O): ").upper()
    ai_piece = 'O' if user_piece == 'X' else 'X'
    depth = int(input("Enter search depth (1-9): "))
    use_pruning = input("Use Alpha-Beta pruning? (y/n): ").lower() == 'y'

    current_player = 'X' # X starter altid
    
    while ' ' in game.board and not (game.check_winner('X') or game.check_winner('O')):
        game.print_board()
        if current_player == user_piece:
            move = int(input(f"Your move (0-8): "))
            if not game.make_move(move, user_piece):
                print("Invalid move, try again.")
                continue
        else:
            print(f"AI ({ai_piece}) is thinking...")
            move = game.get_best_move(ai_piece, depth, use_pruning)
            game.make_move(move, ai_piece)
        
        current_player = 'O' if current_player == 'X' else 'X'

    game.print_board()
    if game.check_winner(user_piece): print("You win!")
    elif game.check_winner(ai_piece): print("AI wins!")
    else: print("It's a draw!")

if __name__ == "__main__":
    play_game()