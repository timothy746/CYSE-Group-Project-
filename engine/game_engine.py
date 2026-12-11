
"""Main game loop and integration point for game features."""

from engine.state import GameState
import os

class GameEngine:

    def __init__(self, loaded_data=None):
        self.state = GameState()
        self.save_file = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "savegame.txt"
        )
        #Locations

        self.locations = {
            "University Library": {
                "description": "You are in the quiet university library.",
                "connections": ["Student Hallway"],
            },
            "Student Hallway": {
                "description": "The hallway is empty. The campus seems unusually quiet.",
                "connections": [
                    "University Library",
                    "Security Office",
                    "Computer Lab"
                ],
            },
            "Security Office": {
                "description": "You are outside the campus security office.",
                "connections": ["Student Hallway"],
            },
            "Computer Lab": {
                "description": "Rows of computers fill the dark computer lab.",
                "connections": [
                    "Student Hallway",
                    "Underground Tunnel"
                ],
            },
            "Underground Tunnel": {
                "description": "A narrow tunnel runs beneath the university.",
                "connections": ["Computer Lab"],
            },
        }

        if loaded_data is not None:
            self.state.from_dict(loaded_data)

    # Game initialization

    def run(self):
        """Starts and maintains the main game loop."""

        print("\n=============================")
        print("    ESCAPE THE UNIVERSITY")
        print("=============================")

        if not self.state.player_name:
            self.state.player_name = self.get_player_name()

        print(f"\nWelcome, {self.state.player_name}.")
        print("You stayed late to study, but the campus has gone into lockdown.")
        print("Find a way to leave the university.\n")

        while self.state.running:
            self.show_location()
            self.show_commands()

            command = input("\nWhat would you like to do? ").strip().lower()

            self.handle_command(command)

        self.show_ending()

    def get_player_name(self):
        """Gets the player's name."""

        name = input("Enter your player name: ").strip()

        if name == "":
            return "Player"

        return name

    # Location System

    def show_location(self):
        """Displays the current location and available exits."""

        location = self.locations[self.state.current_location]

        print(f"\n--- {self.state.current_location} ---")
        print(location["description"])
        print("Connected locations:")

        for destination in location["connections"]:
            print(f"- {destination}")

    def move_player(self):
        """Moves the player to a connected location."""

        current = self.locations[self.state.current_location]
        choices = current["connections"]

        print("\nWhere would you like to go?")

        for index, destination in enumerate(choices, start=1):
            print(f"{index}. {destination}")

        choice = input(
            "Enter a location number (or press Enter to cancel): "
        ).strip()

        if choice == "":
            print("Movement cancelled.")
            return

        if not choice.isdigit():
            print("Please enter a number from the list.")
            return

        choice_number = int(choice)

        if choice_number < 1 or choice_number > len(choices):
            print("That number is not one of the available locations.")
            return

        destination = choices[choice_number - 1]

        self.state.move_to(destination)

        print(f"You moved to {destination}.")

    # Command System

    def show_commands(self):
        """Displays the available commands."""

        print("\nCommands: move, status, save, help, quit")

    def handle_command(self, command):
        """Processes the player's command."""

        if command == "move":
            self.move_player()

        elif command == "status":
            print("\n" + self.state.get_status())

        elif command == "save":
            self.save_game()

        elif command == "help":
            self.show_help()

        elif command == "quit":
            self.state.finish(
                "You left the game before finding an exit."
            )

        else:
            print(
                "That command is not recognized. "
                "Type 'help' to see the commands."
            )

    def show_help(self):
        """Displays instructions for the game."""

        print("\nCORE ENGINE HELP")
        print("move   - Travel to a connected location.")
        print("status - Display your current game state.")
        print("save   - Save your current progress.")
        print("help   - Display this help message.")
        print("quit   - End the current game session.")

    # Saving System

    def save_game(self):
        """Saves the player's current progress to a text file."""

        try:
            with open(self.save_file, "w") as file:

                file.write(self.state.player_name + "\n")
                file.write(self.state.current_location + "\n")

                file.write(str(len(self.state.visited_locations)) + "\n")

                for location in self.state.visited_locations:
                    file.write(location + "\n")

            print("\nGame saved successfully!")

        except OSError as e:
            print("\nUnable to save the game.")
            print("Error details:", e)

    # Loading System

    def load_data(self):
        """Reads saved information from the text file."""

        try:
            with open(self.save_file, "r") as file:

                player_name = file.readline().strip()
                current_location = file.readline().strip()

                number_of_locations = int(file.readline().strip())

                visited_locations = []

                for i in range(number_of_locations):
                    location = file.readline().strip()
                    visited_locations.append(location)

                # Check that all saved locations are valid.
                if current_location not in self.locations:
                    print("The saved location is invalid.")
                    return None

                for location in visited_locations:
                    if location not in self.locations:
                        print("The save file contains an invalid location.")
                        return None

                if current_location not in visited_locations:
                    print("The save file contains invalid progress.")
                    return None

                if player_name == "":
                    print("The saved player name is invalid.")
                    return None

                return {
                    "player_name": player_name,
                    "current_location": current_location,
                    "visited_locations": visited_locations
                }

        except FileNotFoundError:
            print("\nNo saved game was found.")
            return None

        except (ValueError, IndexError):
            print("\nThe save file is corrupted or invalid.")
            return None

        except OSError:
            print("\nUnable to access the save file.")
            return None

    def load_game(self):
        """Loads saved progress and starts the game."""

        loaded_data = self.load_data()

        if loaded_data is None:
            return

        self.state.from_dict(loaded_data)

        print("\nGame loaded successfully!")

        self.run()

    # Ending

    def show_ending(self):
        """Displays the game ending."""

        print("\n=============================")
        print("          GAME OVER")
        print("=============================")

        if self.state.ending is not None:
            print(self.state.ending)

        print("Thanks for playing.")
