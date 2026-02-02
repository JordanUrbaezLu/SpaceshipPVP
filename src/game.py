"""
Main game loop and game state management.

This module contains the core game loop and win condition checking.
"""

import pygame
from . import config
from . import display
from . import assets
from . import player as player_module
from . import projectiles
from . import powerups
from . import rendering


# =============================================================================
# WIN CONDITION CHECKING
# =============================================================================

def check_winner(players: list, mode: str) -> str:
    """
    Check if there's a winner.
    
    Args:
        players: List of all players
        mode: Game mode ("1v1" or "2v2")
    
    Returns:
        Winner text if game is over, empty string otherwise
    """
    alive_players = player_module.get_alive_players(players)
    
    if mode == "1v1":
        if len(alive_players) == 1:
            return f"{alive_players[0]['name']} wins!"
        elif len(alive_players) == 0:
            return "Draw!"
    else:
        # 2v2 mode - check team survival
        team_counts = {"A": 0, "B": 0}
        for p in alive_players:
            if p["team"] in team_counts:
                team_counts[p["team"]] += 1
        
        if team_counts["A"] == 0 and team_counts["B"] == 0:
            return "Draw!"
        elif team_counts["A"] == 0 and team_counts["B"] > 0:
            return "Team B wins!"
        elif team_counts["B"] == 0 and team_counts["A"] > 0:
            return "Team A wins!"
    
    return ""


# =============================================================================
# INPUT HANDLING
# =============================================================================

def handle_shooting_input(event: pygame.event.Event, player: dict, current_time: int) -> None:
    """
    Handle shooting input for a player.
    
    Args:
        event: Pygame key event
        player: Player state dictionary
        current_time: Current game time
    """
    keys = player["keys"]
    
    if event.key == keys["shoot"]:
        projectiles.try_shoot(player, current_time)
    
    if event.key == keys["fireball"]:
        projectiles.try_shoot_fireball(player)


# =============================================================================
# MAIN GAME LOOP
# =============================================================================

def run_game(mode: str) -> None:
    """
    Run the main game loop.
    
    Args:
        mode: Game mode ("1v1" or "2v2")
    """
    # Start fresh music
    assets.Music.start(force_new=True)
    
    # Create players
    players = player_module.create_players(mode)
    
    # Initialize power-up state
    powerup_state = powerups.PowerUpState()
    
    # Game clock
    clock = pygame.time.Clock()
    
    # Main game loop
    running = True
    while running:
        clock.tick(config.FPS)
        current_time = pygame.time.get_ticks()
        
        # Get frozen status for all players
        frozen_map = player_module.get_frozen_map(players, current_time)
        
        # Update laser timer
        powerups.update_laser(powerup_state)
        
        # Update power-up spawns
        powerups.update_spawns(powerup_state)
        
        # Process events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            
            if event.type == pygame.KEYDOWN:
                # Escape to quit
                if event.key == pygame.K_ESCAPE:
                    return
                
                # Handle shooting for each player
                for player in players:
                    if player["health"] <= 0:
                        continue
                    if frozen_map[player["id"]]:
                        continue
                    handle_shooting_input(event, player, current_time)
        
        # Check power-up collisions
        powerups.check_collisions(powerup_state, players, current_time)
        
        # Update blackhole
        powerups.update_blackhole(powerup_state)
        
        # Update frozen map (may have changed from ice power-up)
        frozen_map = player_module.get_frozen_map(players, current_time)
        
        # Check win conditions
        winner_text = check_winner(players, mode)
        if winner_text:
            rendering.fade_to_black(players, powerup_state, frozen_map)
            rendering.draw_winner(winner_text)
            return
        
        # Draw the game
        rendering.draw_game(players, powerup_state, frozen_map)
        
        # Handle player movement
        keys_pressed = pygame.key.get_pressed()
        for player in players:
            if player["health"] <= 0:
                continue
            if frozen_map[player["id"]]:
                continue
            player_module.handle_movement(keys_pressed, player, player["velocity"])
        
        # Apply blackhole pull
        powerups.apply_blackhole_pull(powerup_state, players)
        
        # Update projectiles
        projectiles.update_projectiles(players, powerup_state.get_laser_info())
