
class GameState:

    def __init__(self):
        self.player_name = None
        self.current_scene = "library"

        self.inventory = []

        self.flags = {
            "password_solved": False,
            "navigation_solved": False
        }

        self.running = True
        self.ending = None

    def to_dict(self):
        """Converts the game state into a dictionary."""

        return {
            "player_name": self.player_name,
            "current_scene": self.current_scene,
            "inventory": self.inventory,
            "flags": self.flags
        }

    def from_dict(self, data):
        """Restores the game state from saved information."""

        self.player_name = data.get("player_name")

        self.current_scene = data.get(
            "current_scene", "library"
        )

        self.inventory = data.get("inventory", [])

        self.flags = data.get("flags", {
            "password_solved": False,
            "navigation_solved": False
        })

        self.running = True
        self.ending = None

    def get_status(self):
        """Displays the player's current progress."""

        return (
            f"Player: {self.player_name}\n"
            f"Current Scene: {self.current_scene}\n"
            f"Inventory: {', '.join(self.inventory)}"
        )

    def finish(self, ending):
        """Ends the current game."""

        self.ending = ending
        self.running = False
