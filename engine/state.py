
class GameState:

    def __init__(self):
        self.player_name = None
        self.current_location = "University Library"
        self.visited_locations = ["University Library"]
        self.running = True
        self.ending = None

    def to_dict(self):
        #Converts the current game state into a dictionary.

        return {
            "player_name": self.player_name,
            "current_location": self.current_location,
            "visited_locations": self.visited_locations
        }

    def from_dict(self, data):
        #Restores the game state from saved information.

        self.player_name = data["player_name"]
        self.current_location = data["current_location"]
        self.visited_locations = data["visited_locations"]

        self.running = True
        self.ending = None

    def get_status(self):
        #Returns information about the player's progress.

        return (
            f"Player: {self.player_name}\n"
            f"Location: {self.current_location}\n"
            f"Visited: {', '.join(self.visited_locations)}"
        )

    def move_to(self, destination):
        #Changes the player's current location.

        self.current_location = destination

        if destination not in self.visited_locations:
            self.visited_locations.append(destination)

    def finish(self, ending):
        #Ends the current game.

        self.ending = ending
        self.running = False
