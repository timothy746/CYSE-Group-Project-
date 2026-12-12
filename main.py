"""
Entry point for Escape the University.

Run this file from the project folder:
    python main.py
"""

from engine.game_engine import GameEngine
from security.security import log_event, prompt_int


def title_screen():
    print("Welcome to the Escape the University!")

def how_to_play():
    print("\nHow to Play:")
    print("This is a text-based adventure game where you navigate through a university, to, well, you read the title, didn't you?")
    print("During the game, you will be presented with several options to choose from after being informed of the situation you may find yourself in.")
    print("In-game commands include Inventory, Status, Talk, Save, Load, and Quit. Technically, you can escape the university easily by quitting, but that's no fun.")
    print("The choices you make will influence the outcome of the game, so choose wisely! Talk to people, collect items, solve puzzles! They may hold the key to what you will need next.")
    print("Finally, your goal is escaping the university! No more hints for you. Shoo! Go play the game")
    input("Enter anything to return to the main menu: ").strip().lower()
    
def main_menu():
    print()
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
    print("Loading...")
    engine = GameEngine()
    engine.load_game()
   
    
def main():
    log_event("Game Started!", "INFO", "Title Screen Displayed. Professor Saad, can you give me an A, please?")
    title_screen()
    game_running = True
    while game_running:
        main_menu()
        choice = prompt_int("Enter your choice (1-4): ", 1, 4)
        if choice == 1:
            start_game()
        elif choice == 2:
            load_game()
        elif choice == 3:
            how_to_play()
        elif choice == 4:
            print("Aw, man! You don't want to escape the university!? Okayyyy, I guess you can leave. \nBut remember, the university is a trap! You can't escape it! Just kidding, you can leave. Bye!")
            game_running = False

    log_event("GAME ENDED!", "INFO", "Player exited the game. hi Professor Saad")


if __name__ == '__main__':
    main()
