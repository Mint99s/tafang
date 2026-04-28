import os
import sys

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.tower_defense import TowerDefenseGame

def main():
    # Create game instance
    game = TowerDefenseGame()
    
    # Run the game
    game.run()

if __name__ == "__main__":
    main()
