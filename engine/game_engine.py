
"""Main game loop and integration point for game features."""

from pathlib import Path

from engine.state import GameState
from content.story import (
    story,
    get_next_scene,
    is_ending,
    handle_story_interaction
)

from systems.inventory import show_inventory as display_inventory
from systems.challenges import computer_lab_override_challenge

from security.save_load import (
    save_game as secure_save_game,
    load_game as secure_load_game
)


class GameEngine:

    def __init__(self, loaded_data=None):
        self.state = GameState()

        # Keep the save file in the main project folder.
        self.save_file = (
            Path(__file__).resolve().parent.parent / "savegame.json"
        )

        if loaded_data is not None:
            self.state.from_dict(loaded_data)

    # Game Initialization

    def run(self):
        """Starts and maintains the main game loop."""

        print("\n=============================")
        print("    ESCAPE THE UNIVERSITY")
        print("=============================")

        if not self.state.player_name:
            self.state.player_name = self.get_player_name()

        print(f"\nWelcome, {self.state.player_name}!")
        print("You stayed late to study, but the campus has gone into lockdown.")
        print("Find a way to leave the university.\n")

        while self.state.running:

            current_scene = self.state.current_scene

            # Check whether the scene exists.
            if current_scene not in story:
                print("Error: The current story scene does not exist.")
                self.state.finish("The game could not continue.")
                break

            scene = story[current_scene]

            # Check for an ending.
            if is_ending(current_scene):
                self.state.finish(scene["description"])
                break

            print("\n-----------------------------")
            print(scene["description"])
            print("-----------------------------")

            # Display available story choices.
            for choice, description in scene["choices"].items():
                print(f"{choice}. {description}")

            print(
                "\nOther commands: inventory, status, talk, save, load, quit"
            )

            player_choice = input("\nEnter your choice: ").strip().lower()

            # Additional game commands.

            if player_choice == "inventory":
                self.show_inventory()
                continue

            elif player_choice == "status":
                print(self.state.get_status())
                continue

            elif player_choice == "talk":
                self.handle_npc_interaction(current_scene)
                continue

            elif player_choice == "save":
                self.save_game()
                continue

            elif player_choice == "load":
                if self.load_saved_state():
                    print("Your saved progress has been restored.")
                continue

            elif player_choice == "quit":
                self.state.finish(
                    "You left the game before finding an exit."
                )
                break

            # Validate the story choice.
            if player_choice not in scene["choices"]:
                print("Invalid choice. Please try again.")
                continue

            # Run the computer lab challenge.
            if current_scene == "password_challenge":
                if player_choice == "1":
                    self.password_challenge()

            # Run the tunnel navigation challenge.
            elif current_scene == "tunnel_challenge":
                if player_choice == "1":
                    self.navigation_challenge()

            # Determine the next scene.
            next_scene = get_next_scene(
                current_scene,
                player_choice,
                self.state.inventory,
                self.state.flags
            )

            self.state.current_scene = next_scene

            # Keep track of visited scenes.
            if next_scene not in self.state.visited_locations:
                self.state.visited_locations.append(next_scene)

        self.show_ending()

    # NPC Interactions

    def handle_npc_interaction(self, current_scene):
        """Allows the player to choose how to interact with an NPC."""

        npc_options = {
            "library": [
                "Ask the librarian for a campus map",
                "Leave the conversation"
            ],
            "security_office": [
                "Ask about the security system",
                "Leave the conversation"
            ],
            "professor_office": [
                "Ask the professor for a keycard",
                "Leave the conversation"
            ],
            "computer_lab": [
                "Ask the technician for help",
                "Leave the conversation"
            ],
            "underground_tunnel": [
                "Ask the janitor for a flashlight",
                "Leave the conversation"
            ]
        }

        if current_scene not in npc_options:
            print("There is nobody available to talk to here.")
            return

        print("\nYou approach the person in the room.")

        options = npc_options[current_scene]

        for number, description in enumerate(options, start=1):
            print(f"{number}. {description}")

        npc_choice = input("Enter your choice: ").strip()

        if npc_choice == "1":
            handle_story_interaction(
                current_scene,
                npc_choice,
                self.state.inventory
            )

        elif npc_choice == "2":
            print("You leave the conversation.")

        else:
            print("Invalid choice. No interaction took place.")

    # Player Information

    def get_player_name(self):
        """Gets the player's name."""

        name = input("Enter your player name: ").strip()

        if name == "":
            return "Player"

        return name

    # Inventory

    def show_inventory(self):
        """Displays the player's collected items."""

        print("\nYOUR INVENTORY")
        display_inventory(self.state.inventory)

    # Challenges

    def password_challenge(self):
        """Runs the computer lab password challenge."""

        result = computer_lab_override_challenge(self.state)

        if result["passed"]:
            print("The computer lab challenge has been completed!")
            self.state.flags["password_solved"] = True
        else:
            print("The password challenge was not completed.")

    def navigation_challenge(self):
        """Runs the tunnel navigation puzzle."""

        print("\nNAVIGATION CHALLENGE")
        print("The tunnel splits into two directions.")

        answer = input("Choose left or right: ").strip().lower()

        if answer == "left":
            print("Correct! You found the right direction.")
            self.state.flags["navigation_solved"] = True
        else:
            print("Incorrect direction. Try again later.")

    # Saving System

    def save_game(self):
        """Saves the current game state."""

        if secure_save_game(
            self.state.to_dict(),
            self.save_file
        ):
            print("Game saved successfully!")
        else:
            print("Unable to save the game.")

    # Loading System

    def load_saved_state(self):
        """Loads saved game data into the current game."""

        loaded_data, message = secure_load_game(self.save_file)

        print(message)

        if loaded_data is None:
            return False

        self.state.from_dict(loaded_data)
        return True

    def load_game(self):
        """Loads a saved game and starts playing."""

        if self.load_saved_state():
            self.run()

    # Ending

    def show_ending(self):
        """Displays the game ending."""

        if self.state.ending is None:
            return

        print("\n=============================")
        print("          GAME OVER")
        print("=============================")

        print(self.state.ending)
        print("Thanks for playing.")
