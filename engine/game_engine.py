"""Main game loop and integration point for game features."""

from engine.state import GameState


class GameEngine:
    """
    Runs the game and connects the different parts of the program.

    Story events, NPC interactions, inventory, challenges, and saving/loading
    can be connected to this class by the teammates working on those features.
    """

    def __init__(self, loaded_data=None):
        self.state = GameState()

        # Basic layout for testing the core engine.
        # Can expand the locations and connect story events.
        self.locations = {
            "University Library": {
                "description": "You are in the quiet university library.",
                "connections": ["Student Hallway"],
            },
            "Student Hallway": {
                "description": "The hallway is empty. The campus seems unusually quiet.",
                "connections": ["University Library", "Security Office", "Computer Lab"],
            },
            "Security Office": {
                "description": "You are outside the campus security office.",
                "connections": ["Student Hallway"],
            },
            "Computer Lab": {
                "description": "Rows of computers fill the dark computer lab.",
                "connections": ["Student Hallway", "Underground Tunnel"],
            },
            "Underground Tunnel": {
                "description": "A narrow tunnel runs beneath the university.",
                "connections": ["Computer Lab"],
            },
        }
        # Access previously loaded data
        if loaded_data is not None:
            self.state.player_name = loaded_data.get("player_name", "Player")

            location = loaded_data.get("current_location", "University Library")

            if location in self.locations:
                self.state.current_location = location

            self.state.visited_locations = loaded_data.get(
                "visited_locations", [self.state.current_location]
            )
    def run(self):
        """Starts and maintains the main game loop."""
        print("\n=============================")
        print("    ESCAPE THE UNIVERSITY")
        print("=============================")
        if self.state.player_name is not None:
            self.state.player_name=self.state.player_name
        else:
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
        """Ask for a player name and provide a default for blank input."""
        name = input("Enter your player name: ").strip()

        if name == "":
            return "Player"

        return name

    def show_location(self):
        """Display the current location and its available exits."""
        location = self.locations[self.state.current_location]
        print(f"\n--- {self.state.current_location} ---")
        print(location["description"])
        print("Connected locations:")

        for destination in location["connections"]:
            print(f"- {destination}")

    def show_commands(self):
        """Display the commands currently supported by the core engine."""
        print("\nCommands: move, status, help, quit")

    def handle_command(self, command):
        """Direct a player's command to the appropriate engine method."""
        if command == "move":
            self.move_player()
        elif command == "status":
            print("\n" + self.state.get_status())
        elif command == "help":
            self.show_help()
        elif command == "quit":
            self.state.finish("You left the game before finding an exit.")
        else:
            print("That command is not recognized. Type 'help' to see the commands.")

    def move_player(self):
        """Validate a destination and update the player's location."""
        current = self.locations[self.state.current_location]
        choices = current["connections"]

        print("\nWhere would you like to go?")
        for index, destination in enumerate(choices, start=1):
            print(f"{index}. {destination}")

        choice = input("Enter a location number (or press Enter to cancel): ").strip()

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

    def show_help(self):
        """Explain the commands handled by the core engine."""
        print("\nCORE ENGINE HELP")
        print("move   - Travel to a connected location.")
        print("status - Display the current game state.")
        print("help   - Display this help message.")
        print("quit   - End the current game session.")

    def show_ending(self):
        """Display the reason the game loop ended."""
        print("\n=============================")
        print("          GAME OVER")
        print("=============================")
        if self.state.ending is not None:
            print(self.state.ending)
        print("Thanks for playing.")
