"""
Entry point for Escape the University.

Run this file from the project folder:
    python main.py
"""

from engine.game_engine import GameEngine

def title_screen():
    print("Welcome to the Escape the University!")

def how_to_play():
    print("Waiting for Story and gameplay")
    answ = input("Enter anything to return to the main menu: ").strip().lower()
    if len(answ) >= 0 or None:
        return
    
def main_menu():
    print("1. Start Game")
    print("2. Load Game")
    print("3. How to Play")
    print("4. Exit")

def get_choice():
    while True:
        try:
            player_choice = int(input("Enter your choice (1-4): "))
            if player_choice not in [1, 2, 3, 4]:
                raise ValueError("Look, we're trying to escape the University, not the program. Enter a number from 1-4.")
            return player_choice
        except ValueError as e:
            print("Error:", e)

def start_game():
    print("Starting the game...")
    print("Loading...")
    print("Loading...")
    print("Loading...")
    engine = GameEngine()
    engine.run()

def load_game():
    print("Not sure why you want to come back to the University you're trying to escape..., but okay. Loading game...")
    engine = GameEngine()
    gameLoaded = engine.load_game()
   
    
def main():
    title_screen()
    game_running = True
    while game_running:
        main_menu()
        choice = get_choice()
        if choice == 1:
            start_game()
        elif choice == 2:
            load_game()
        elif choice == 3:
            how_to_play()
        elif choice == 4:
            print("Aw, man! You don't want to escape the university!? Okayyyy, I guess you can leave. \nBut remember, the university is a trap! You can't escape it! Just kidding, you can leave. Bye!")
            game_running = False
            break


if __name__ == '__main__':
    main()
