
class GameState:

    def __init__(self, player_name=None):
        self.player_name = player_name
        self.current_scene = "library"
        self.inventory = []

        self.flags = {
            "password_solved": False,
            "navigation_solved": False
        }

        self.running = True
        self.ending = None

        # Used by the existing save/load module.
        self.visited_locations = ["library"]

    # Compatibility with Hakar's saveload.py

    @property
    def current_location(self):
        return self.current_scene

    @current_location.setter
    def current_location(self, location):
        self.current_scene = location

        if location not in self.visited_locations:
            self.visited_locations.append(location)

    # Saving and Loading State

    def to_dict(self):
        return {
            "player_name": self.player_name,
            "current_scene": self.current_scene,
            "inventory": self.inventory,
            "flags": self.flags,
            "running": self.running,
            "ending": self.ending,
            "visited_locations": self.visited_locations
        }

    def from_dict(self, data):
        self.player_name = data.get("player_name")

        self.current_scene = data.get(
            "current_scene",
            data.get("current_location", "library")
        )

        self.inventory = data.get("inventory", [])

        self.flags = data.get("flags", {
            "password_solved": False,
            "navigation_solved": False
        })

        self.running = data.get("running", True)
        self.ending = data.get("ending", None)

        self.visited_locations = data.get(
            "visited_locations",
            [self.current_scene]
        )

    # Player Status

    def get_status(self):
        return (
            f"Player: {self.player_name}\n"
            f"Current Scene: {self.current_scene}\n"
            f"Inventory: {', '.join(self.inventory)}"
        )

    # Ending

    def finish(self, ending):
        self.ending = ending
        self.running = False
