"""
Entry point for Escape the University.

Run this file from the project folder:
    python main.py
"""

from engine.game_engine import GameEngine


def main():
    game = GameEngine()
    game.run()


if __name__ == "__main__":
    main()
