#!/usr/bin/env python3
"""
SpaceshipPVP - A multiplayer space battle game.

This is the main entry point for the game.
Run this file to start the game.

Usage:
    python main.py
"""

from src.menu import run_main_menu
from src.game import run_game


def main():
    """
    Main game loop.
    
    Continuously shows the main menu and starts games until the user quits.
    """
    while True:
        # Show main menu and get selected game mode
        mode = run_main_menu()
        
        # None means user quit
        if mode is None:
            break
        
        # Run the game with selected mode
        run_game(mode)


if __name__ == "__main__":
    main()
