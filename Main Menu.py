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
    print("Okay, there is no game yet! But maybe you can enjoy a nice joke?")
    while True:
        try:
            answer = input("Do you want to hear a joke? (y/n): ").strip().lower()
            if answer not in ['y', 'n', 'yes', 'no']:
                raise ValueError("Invalid input. Please enter 'y' or 'n'. If you want to get cute, enter 'yes' or 'no'.")
            if answer == 'y':
                print("Why do snowmen wear hats? Because their heads are cold! Haha! Get it? Because snowmen are made of snow, and snow is cold, so their heads are cold! I know, I know, it's a classic. But hey, at least it's better than the game we don't have yet!")
                return
            elif answer == 'yes':
               print("Why do snowmen wear hats? Because their heads are cold! Haha! Get it? Because snowmen are made of snow, and snow is cold, so their heads are cold! I know, I know, it's a classic. But hey, at least it's better than the game we don't have yet!")
               return
            if answer == 'n':
                print("Too bad! Why do snowmen wear hats? Because their heads are cold! Haha! Get it? Because snowmen are made of snow, and snow is cold, so their heads are cold! I know, I know, it's a classic. But hey, at least it's better than the game we don't have yet!")
                return
            elif answer == 'no':
                print("Too bad! Why do snowmen wear hats? Because their heads are cold! Haha! Get it? Because snowmen are made of snow, and snow is cold, so their heads are cold! I know, I know, it's a classic. But hey, at least it's better than the game we don't have yet!")
                return
        except ValueError as e:
            print("Error:", e)



def load_game():
    print("Loading game...")
    print("Loading game...")
    print("Loading game...")
    print('...loading...game... there is no game')
    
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