"""
Player management.

This module handles player creation, configuration, and movement.
"""

import pygame
from . import config
from . import display
from . import assets


# =============================================================================
# PLAYER CONFIGURATIONS
# =============================================================================

def get_player_configs() -> list:
    """
    Get the base player configurations for 2v2 mode.
    Returns a list of player config dictionaries.
    """
    return [
        {
            "id": "P1",
            "name": "Player 1",
            "color": config.YELLOW,
            "image": assets.Sprites.yellow_spaceship,
            "start_pos": (display.START_MARGIN_X, display.SCREEN_HEIGHT // 3 - 60),
            "direction": "right",
            "team": "A",
            "keys": config.CONTROLS_2V2_P1
        },
        {
            "id": "P2",
            "name": "Player 2",
            "color": config.RED,
            "image": assets.Sprites.red_spaceship,
            "start_pos": (display.END_MARGIN_X - config.SHIP_COLLISION_WIDTH, display.SCREEN_HEIGHT // 3 - 60),
            "direction": "left",
            "team": "B",
            "keys": config.CONTROLS_2V2_P2
        },
        {
            "id": "P3",
            "name": "Player 3",
            "color": config.RED,
            "image": assets.Sprites.red_spaceship,
            "start_pos": (display.START_MARGIN_X, 2 * display.SCREEN_HEIGHT // 3 - 60),
            "direction": "right",
            "team": "A",
            "keys": config.CONTROLS_2V2_P3
        },
        {
            "id": "P4",
            "name": "Player 4",
            "color": config.RED,
            "image": assets.Sprites.red_spaceship,
            "start_pos": (display.END_MARGIN_X - config.SHIP_COLLISION_WIDTH, 2 * display.SCREEN_HEIGHT // 3 - 60),
            "direction": "left",
            "team": "B",
            "keys": config.CONTROLS_2V2_P4
        }
    ]


def create_player(cfg: dict) -> dict:
    """
    Create a player state dictionary from a configuration.
    
    Args:
        cfg: Player configuration dictionary
    
    Returns:
        Player state dictionary with all runtime properties
    """
    rect = pygame.Rect(
        cfg["start_pos"][0],
        cfg["start_pos"][1],
        config.SHIP_COLLISION_WIDTH,
        config.SHIP_COLLISION_HEIGHT
    )
    
    return {
        # Identity
        "id": cfg["id"],
        "name": cfg["name"],
        "team": cfg["team"],
        
        # Appearance
        "color": cfg["color"],
        "image": cfg["image"],
        
        # Position and movement
        "rect": rect,
        "direction": cfg["direction"],
        "velocity": config.BASE_VELOCITY,
        
        # Controls
        "keys": cfg["keys"],
        
        # Health and status
        "health": config.MAX_HEALTH,
        "dead": False,
        "shield_hp": 0,
        
        # Timed effects (0 = not active)
        "freeze_until": 0,
        "ice_bullet_until": 0,
        
        # Projectiles
        "bullets": [],
        "fireballs": [],
        "ice_bullets": []
    }


def create_players(mode: str) -> list:
    """
    Create all players for the specified game mode.
    
    Args:
        mode: Game mode ("1v1" or "2v2")
    
    Returns:
        List of player state dictionaries
    """
    all_configs = get_player_configs()
    
    if mode == "1v1":
        # Select only P1 and P2, override controls for 1v1
        selected_configs = [cfg.copy() for cfg in all_configs if cfg["id"] in ("P1", "P2")]
        for cfg in selected_configs:
            if cfg["id"] == "P1":
                cfg["keys"] = config.CONTROLS_1V1_P1
            elif cfg["id"] == "P2":
                cfg["keys"] = config.CONTROLS_1V1_P2
    else:
        selected_configs = all_configs
    
    return [create_player(cfg) for cfg in selected_configs]


# =============================================================================
# PLAYER MOVEMENT
# =============================================================================

def handle_movement(keys_pressed: pygame.key.ScancodeWrapper, player: dict, velocity: int) -> None:
    """
    Handle player movement based on pressed keys.
    
    Args:
        keys_pressed: Current keyboard state
        player: Player state dictionary
        velocity: Movement speed to use
    """
    rect = player["rect"]
    keys = player["keys"]
    
    if keys_pressed[keys["left"]] and rect.x - velocity > 0:
        rect.x -= velocity
    
    if keys_pressed[keys["right"]] and rect.x + velocity + rect.width < display.SCREEN_WIDTH:
        rect.x += velocity
    
    if keys_pressed[keys["up"]] and rect.y - velocity > 0:
        rect.y -= velocity
    
    if keys_pressed[keys["down"]] and rect.y + velocity + rect.height < display.SCREEN_HEIGHT:
        rect.y += velocity


# =============================================================================
# PLAYER STATE MANAGEMENT
# =============================================================================

def mark_dead(player: dict) -> None:
    """
    Mark a player as dead and clean up their state.
    
    Args:
        player: Player state dictionary
    """
    player["health"] = 0
    player["dead"] = True
    player["bullets"].clear()
    player["fireballs"].clear()
    player["ice_bullets"].clear()
    player["freeze_until"] = 0
    player["ice_bullet_until"] = 0
    player["shield_hp"] = 0


def apply_damage(player: dict, amount: int) -> None:
    """
    Apply damage to a player, considering shield absorption.
    
    Args:
        player: Player state dictionary
        amount: Damage amount to apply
    """
    # Shield absorbs damage first
    if player["shield_hp"] > 0:
        absorbed = min(player["shield_hp"], amount)
        player["shield_hp"] -= absorbed
        amount -= absorbed
        if absorbed > 0:
            assets.Sounds.shield_hit.play()
    
    # Apply remaining damage to health
    if amount > 0:
        player["health"] = max(0, player["health"] - amount)
        if player["health"] <= 0 and not player.get("dead"):
            mark_dead(player)


def is_enemy(player_a: dict, player_b: dict) -> bool:
    """
    Check if two players are enemies (different teams).
    
    Args:
        player_a: First player
        player_b: Second player
    
    Returns:
        True if players are on different teams
    """
    return player_a.get("team") != player_b.get("team")


def is_frozen(player: dict, current_time: int) -> bool:
    """
    Check if a player is currently frozen.
    
    Args:
        player: Player state dictionary
        current_time: Current game time in milliseconds
    
    Returns:
        True if player is frozen
    """
    return current_time < player["freeze_until"]


def has_ice_bullets(player: dict, current_time: int) -> bool:
    """
    Check if a player has the ice bullet power-up active.
    
    Args:
        player: Player state dictionary
        current_time: Current game time in milliseconds
    
    Returns:
        True if ice bullets are active
    """
    return current_time < player["ice_bullet_until"]


def get_alive_players(players: list) -> list:
    """
    Get all alive players.
    
    Args:
        players: List of all players
    
    Returns:
        List of alive players
    """
    return [p for p in players if p["health"] > 0 and not p.get("dead")]


def get_frozen_map(players: list, current_time: int) -> dict:
    """
    Create a mapping of player IDs to their frozen status.
    
    Args:
        players: List of all players
        current_time: Current game time in milliseconds
    
    Returns:
        Dictionary mapping player ID to frozen status
    """
    return {p["id"]: is_frozen(p, current_time) for p in players}
