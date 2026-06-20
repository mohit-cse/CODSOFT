from tictactoe.game import Game
from tictactoe.ai import find_best_move


def prompt_move(game: Game) -> int:
    while True:
        try:
            val = input("Enter move (0-8): ")
            i = int(val)
            if i in game.available_moves():
                return i
            print("Invalid move or spot taken. Try again.")
        except ValueError:
            print("Please enter a number between 0 and 8.")


def main():
    game = Game()
    print("Welcome to Tic Tac Toe! You are X, AI is O")
    while True:
        print(game)
        # Human move
        move = prompt_move(game)
        game.make_move(move, "X")
        if game.current_winner("X"):
            print(game)
            print("You win!")
            break
        if game.is_draw():
            print(game)
            print("Draw!")
            break
        # AI move
        ai_move = find_best_move(game.board, ai_player="O")
        if ai_move is None:
            print(game)
            print("Draw!")
            break
        game.make_move(ai_move, "O")
        if game.current_winner("O"):
            print(game)
            print("AI wins!")
            break


if __name__ == "__main__":
    main()
