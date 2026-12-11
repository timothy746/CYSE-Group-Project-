
"""Main game loop and integration point for game features."""

from engine.state import GameState
import os
from content.story import (
    story,
    get_next_scene,
    is_ending,
    handle_story_interaction
)


class GameEngine:

    def __init__(self, loaded_data=None):
        self.state = GameState()
        self.save_file = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"savegame.txt"
)

        if loaded_data is not None:
            self.state.from_dict(loaded_data)

    # Game Initialization

    def run(self):
        #Starts and maintains the main game loop.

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
            scene = story[current_scene]

            print("\n-----------------------------")
            print(scene["description"])
            print("-----------------------------")

            # Check whether the player reached an ending.
            if is_ending(current_scene):
                self.state.finish(scene["description"])
                break

            # Display available choices.
            for choice, description in scene["choices"].items():
                print(f"{choice}. {description}")

            print("\nOther commands: inventory, status, save, quit")

            player_choice = input("\nEnter your choice: ").strip().lower()

            # Handle additional game commands.
            if player_choice == "inventory":
                self.show_inventory()
                continue

            elif player_choice == "status":
                print(self.state.get_status())
                continue

            elif player_choice == "save":
                self.save_game()
                continue

            elif player_choice == "quit":
                self.state.finish("You left the game before finding an exit.")
                break

            # Validate the story choice.
            if player_choice not in scene["choices"]:
                print("Invalid choice. Please try again.")
                continue

            # Handle NPC interactions.
            # Handle NPC interactions separately from story choices.
            if current_scene in [
                "library",
                "security_office",
                "professor_office",
                "computer_lab",
                "underground_tunnel"
            ]:
                self.handle_npc_interaction(current_scene)

            # Run the password challenge.
            if current_scene == "password_challenge":
                if player_choice == "1":
                    self.password_challenge()

            # Run the navigation challenge.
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

        self.show_ending()


    # NPC Interactions

    def handle_npc_interaction(self, current_scene):
        #Allows the player to choose whether to interact with an NPC.

        print("\nWould you like to talk to someone in the room you are currently in?")
        print("1. Yes")
        print("2. No")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            if current_scene == "library":
                handle_story_interaction(
                    current_scene, "1", self.state.inventory
                )

            elif current_scene == "security_office":
                print("\n1. Ask about the security system")
                print("2. Return to exploring")

                npc_choice = input("Enter your choice: ").strip()

                if npc_choice == "1":
                    handle_story_interaction(
                        current_scene, "1", self.state.inventory
                    )

            elif current_scene == "professor_office":
                print("\n1. Ask the professor for help")
                print("2. Return to exploring")

                npc_choice = input("Enter your choice: ").strip()

                if npc_choice == "1":
                    handle_story_interaction(
                        current_scene, "1", self.state.inventory
                    )

            elif current_scene == "computer_lab":
                print("\n1. Ask the technician for help")
                print("2. Return to exploring")

                npc_choice = input("Enter your choice: ").strip()

                if npc_choice == "1":
                    handle_story_interaction(
                        current_scene, "1", self.state.inventory
                    )

                    # Give the USB drive after talking to the technician.
                    from content.npcs import collect_usb_drive
                    collect_usb_drive(self.state.inventory)

            elif current_scene == "underground_tunnel":
                print("\n1. Ask the janitor for a flashlight")
                print("2. Return to exploring")

                npc_choice = input("Enter your choice: ").strip()

                if npc_choice == "1":
                    handle_story_interaction(
                        current_scene, "1", self.state.inventory
                    )

        elif choice == "2":
            print("You decide to continue exploring.")

        else:
            print("Invalid choice.")

    def get_player_name(self):
        #Gets the player's name.

        name = input("Enter your player name: ").strip()

        if name == "":
            return "Player"

        return name

    # Inventory

    def show_inventory(self):
        """Displays the player's collected items."""

        print("\nYOUR INVENTORY")

        if len(self.state.inventory) == 0:
            print("Your inventory is empty.")
        else:
            for item in self.state.inventory:
                print("- " + item)

    # Challenges

    def password_challenge(self):
        #Runs the password puzzle.

        print("\nPASSWORD CHALLENGE")
        print("Hint: What is 2 + 2?")

        answer = input("Enter the password: ").strip()

        if answer == "4":
            print("Correct! The password puzzle is solved.")
            self.state.flags["password_solved"] = True
        else:
            print("Incorrect password. Try again later.")

    def navigation_challenge(self):
        #Runs the tunnel navigation puzzle.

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
        #Saves the player's progress.

        try:
            with open(self.save_file, "w") as file:

                file.write(self.state.player_name + "\n")
                file.write(self.state.current_scene + "\n")
                file.write(str(len(self.state.inventory)) + "\n")

                for item in self.state.inventory:
                    file.write(item + "\n")

                file.write(
                    str(self.state.flags["password_solved"]) + "\n"
                )

                file.write(
                    str(self.state.flags["navigation_solved"]) + "\n"
                )

            print("Game saved successfully!")

        except OSError as e:
            print("Unable to save the game:", e)

    # Loading System

    def load_data(self):
        #Loads saved game information.

        try:
            with open(self.save_file, "r") as file:

                player_name = file.readline().strip()
                current_scene = file.readline().strip()

                inventory_count = int(file.readline().strip())

                inventory = []

                for i in range(inventory_count):
                    inventory.append(file.readline().strip())

                password_solved = file.readline().strip() == "True"
                navigation_solved = file.readline().strip() == "True"

                if current_scene not in story:
                    print("Invalid saved scene.")
                    return None

                return {
                    "player_name": player_name,
                    "current_scene": current_scene,
                    "inventory": inventory,
                    "flags": {
                        "password_solved": password_solved,
                        "navigation_solved": navigation_solved
                    }
                }

        except FileNotFoundError:
            print("No saved game found.")
            return None

        except (ValueError, IndexError):
            print("The save file is corrupted.")
            return None

        except OSError as e:
            print("Unable to load the game:", e)
            return None

    def load_game(self):
        """Loads and starts a saved game."""

        loaded_data = self.load_data()

        if loaded_data is None:
            return

        self.state.from_dict(loaded_data)

        print("\nGame loaded successfully!")

        self.run()

    # Ending

    def show_ending(self):
        #Displays the game ending.

        print("\n=============================")
        print("          GAME OVER")
        print("=============================")

        if self.state.ending is not None:
            print(self.state.ending)

        print("Thanks for playing.")
