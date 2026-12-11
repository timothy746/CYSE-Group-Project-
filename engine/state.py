"""Stores the current state of the game."""


class GameState:
    """Holds information that the core engine needs while the game runs."""

    def __init__(self, player_name="Player"):
        self.player_name = player_name
        self.current_location = "University Library"
        self.visited_locations = [self.current_location]
        self.running = True
        self.ending = None

    def move_to(self, location):
        """Update the player's location and record the visit."""
        self.current_location = location

        if location not in self.visited_locations:
            self.visited_locations.append(location)

    def finish(self, ending):
        """Record the ending and stop the main game loop."""
        self.ending = ending
        self.running = False

    def get_status(self):
        """Return a simple summary of the current game state."""
        return (
            f"Player: {self.player_name}\n"
            f"Current location: {self.current_location}\n"
            f"Locations visited: {len(self.visited_locations)}"
        )
