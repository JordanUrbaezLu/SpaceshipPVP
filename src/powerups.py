"""
Power-up management.

This module handles power-up spawning, collision detection, and effects.
"""

import random
import math
import pygame
from . import config
from . import display
from . import assets


# =============================================================================
# SPAWN TIMING
# =============================================================================

def scaled_spawn(min_val: int, max_val: int, multiplier: float = None) -> int:
    """
    Calculate a spawn interval with the global spawn rate multiplier.
    
    Args:
        min_val: Minimum spawn interval (before scaling)
        max_val: Maximum spawn interval (before scaling)
        multiplier: Optional custom multiplier (uses global if None)
    
    Returns:
        Random spawn interval in game ticks
    """
    mult = config.SPAWN_RATE_MULTIPLIER if multiplier is None else multiplier
    low = max(1, int(min_val / mult))
    high = max(1, int(max_val / mult))
    return random.randint(low, high)


# =============================================================================
# POWER-UP STATE CLASS
# =============================================================================

class PowerUpState:
    """
    Manages the state of all power-ups in the game.
    
    This class tracks spawn timers, rectangles, and active states for all power-ups.
    """
    
    def __init__(self):
        """Initialize all power-up states."""
        self.reset()
    
    def reset(self):
        """Reset all power-up states for a new game."""
        # Health power-up
        self.health = pygame.Rect(1, 1, 1, 1)
        self.health_spawn = False
        self.health_counter = 0
        self.health_tick = 0
        
        # Flame beam power-up
        self.flame = pygame.Rect(1, 1, 1, 1)
        self.flame_spawn = False
        self.flame_counter = 0
        self.flame_tick = 0
        
        # Ice freeze power-up
        self.ice = pygame.Rect(1, 1, 1, 1)
        self.ice_spawn = False
        self.ice_counter = 0
        self.ice_tick = 0
        
        # Ice ammo power-up
        self.ice_ammo = pygame.Rect(1, 1, 1, 1)
        self.ice_ammo_spawn = False
        self.ice_ammo_counter = 0
        self.ice_ammo_tick = 0
        
        # Lightning power-up
        self.lightning = pygame.Rect(1, 1, 1, 1)
        self.lightning_spawn = False
        self.lightning_counter = 0
        self.lightning_tick = 0
        
        # Shield power-up
        self.shield = pygame.Rect(1, 1, 1, 1)
        self.shield_spawn = False
        self.shield_counter = 0
        self.shield_tick = 0
        
        # Blackhole (special hazard)
        self.blackhole = pygame.Rect(1, 1, 1, 1)
        self.blackhole_spawn = False
        self.blackhole_counter = 0
        self.blackhole_tick = 0
        self.blackhole_timer = 0
        
        # Laser state (not exactly a power-up, but related)
        self.laser_player_id = None
        self.laser_counter = 0
    
    def get_laser_info(self) -> dict:
        """Get laser state as a dictionary for compatibility."""
        return {"player_id": self.laser_player_id, "timer": self.laser_counter}


# =============================================================================
# SPAWN FUNCTIONS
# =============================================================================

def spawn_random_position(hit_width: int, hit_height: int) -> pygame.Rect:
    """
    Create a rectangle at a random position within the playfield.
    
    Args:
        hit_width: Width of the hitbox
        hit_height: Height of the hitbox
    
    Returns:
        Rectangle at a random valid position
    """
    x = random.randint(
        display.PLAYFIELD_MARGIN,
        display.SCREEN_WIDTH - hit_width - display.PLAYFIELD_MARGIN
    )
    y = random.randint(
        display.PLAYFIELD_MARGIN,
        display.SCREEN_HEIGHT - hit_height - display.PLAYFIELD_MARGIN
    )
    return pygame.Rect(x, y, hit_width, hit_height)


def update_spawns(state: PowerUpState) -> None:
    """
    Update all power-up spawn timers and create new power-ups when ready.
    
    Args:
        state: Current power-up state
    """
    # Health - only spawn when counter exactly equals tick (not >=)
    if state.health_counter == 0:
        state.health_tick = scaled_spawn(config.HEALTH_SPAWN_MIN, config.HEALTH_SPAWN_MAX)
    state.health_counter += 1
    if state.health_counter == state.health_tick:
        state.health = spawn_random_position(config.HEALTH_HIT_WIDTH, config.HEALTH_HIT_HEIGHT)
        state.health_spawn = True
    
    # Flame beam
    if state.flame_counter == 0:
        state.flame_tick = scaled_spawn(config.FLAME_SPAWN_MIN, config.FLAME_SPAWN_MAX)
    state.flame_counter += 1
    if state.flame_counter == state.flame_tick:
        # Flame spawns in the center
        state.flame = pygame.Rect(
            display.SCREEN_WIDTH // 2 - config.FLAME_HIT_WIDTH // 2,
            display.SCREEN_HEIGHT // 2 - config.FLAME_HIT_HEIGHT // 2,
            config.FLAME_HIT_WIDTH,
            config.FLAME_HIT_HEIGHT
        )
        state.flame_spawn = True
    
    # Ice freeze
    if state.ice_counter == 0:
        state.ice_tick = scaled_spawn(config.ICE_SPAWN_MIN, config.ICE_SPAWN_MAX)
    state.ice_counter += 1
    if state.ice_counter == state.ice_tick:
        state.ice = spawn_random_position(config.ICE_HIT_WIDTH, config.ICE_HIT_HEIGHT)
        state.ice_spawn = True
    
    # Ice ammo
    if state.ice_ammo_counter == 0:
        state.ice_ammo_tick = scaled_spawn(config.ICE_AMMO_SPAWN_MIN, config.ICE_AMMO_SPAWN_MAX)
    state.ice_ammo_counter += 1
    if state.ice_ammo_counter == state.ice_ammo_tick:
        state.ice_ammo = spawn_random_position(config.ICE_AMMO_HIT_WIDTH, config.ICE_AMMO_HIT_HEIGHT)
        state.ice_ammo_spawn = True
    
    # Lightning
    if state.lightning_counter == 0:
        state.lightning_tick = scaled_spawn(config.LIGHTNING_SPAWN_MIN, config.LIGHTNING_SPAWN_MAX)
    state.lightning_counter += 1
    if state.lightning_counter == state.lightning_tick:
        state.lightning = spawn_random_position(config.LIGHTNING_HIT_WIDTH, config.LIGHTNING_HIT_HEIGHT)
        state.lightning_spawn = True
    
    # Shield
    if state.shield_counter == 0:
        state.shield_tick = scaled_spawn(config.SHIELD_SPAWN_MIN, config.SHIELD_SPAWN_MAX)
    state.shield_counter += 1
    if state.shield_counter == state.shield_tick:
        state.shield = spawn_random_position(config.SHIELD_HIT_WIDTH, config.SHIELD_HIT_HEIGHT)
        state.shield_spawn = True
    
    # Blackhole
    if config.BLACKHOLE_ENABLED:
        if state.blackhole_counter == 0:
            state.blackhole_tick = scaled_spawn(
                config.BLACKHOLE_INTERVAL_MIN,
                config.BLACKHOLE_INTERVAL_MAX,
                multiplier=2.0
            )
        state.blackhole_counter += 1
        if state.blackhole_counter == state.blackhole_tick:
            state.blackhole = spawn_random_position(config.BLACKHOLE_HIT_WIDTH, config.BLACKHOLE_HIT_HEIGHT)
            state.blackhole_spawn = True
            state.blackhole_timer = 0


def update_laser(state: PowerUpState) -> None:
    """
    Update laser beam timer.
    
    Args:
        state: Current power-up state
    """
    if state.laser_player_id is not None:
        state.laser_counter += 1
        if state.laser_counter >= config.LASER_DURATION_TICKS:
            state.laser_player_id = None
            state.laser_counter = 0


def update_blackhole(state: PowerUpState) -> None:
    """
    Update blackhole timer.
    
    Args:
        state: Current power-up state
    """
    if config.BLACKHOLE_ENABLED and state.blackhole_spawn:
        state.blackhole_timer += 1
        if state.blackhole_timer >= config.BLACKHOLE_DURATION_TICKS:
            state.blackhole_spawn = False
            state.blackhole_counter = 0


# =============================================================================
# POWER-UP COLLISION AND EFFECTS
# =============================================================================

def check_collisions(state: PowerUpState, players: list, current_time: int) -> None:
    """
    Check for player collisions with power-ups and apply effects.
    
    Args:
        state: Current power-up state
        players: List of all players
        current_time: Current game time in milliseconds
    """
    # Health
    if state.health_spawn:
        for player in players:
            if player["health"] <= 0:
                continue
            if player["rect"].colliderect(state.health):
                player["health"] = min(config.MAX_HEALTH, player["health"] + config.HEALTH_RESTORE_AMOUNT)
                state.health_spawn = False
                state.health_counter = 0
                assets.Sounds.health_grab.play()
                break
    
    # Flame beam (gives laser)
    if state.flame_spawn:
        for player in players:
            if player["health"] <= 0:
                continue
            if player["rect"].colliderect(state.flame):
                state.laser_player_id = player["id"]
                state.laser_counter = 0
                state.flame_spawn = False
                state.flame_counter = 0
                assets.Sounds.laser.play()
                break
    
    # Ice freeze (freezes enemies)
    if state.ice_spawn:
        for player in players:
            if player["health"] <= 0:
                continue
            if player["rect"].colliderect(state.ice):
                state.ice_spawn = False
                state.ice_counter = 0
                assets.Sounds.freeze.play(maxtime=assets.Sounds.freeze_half_ms)
                # Freeze all enemies
                for target in players:
                    if target["id"] != player["id"] and target["team"] != player["team"]:
                        target["freeze_until"] = current_time + config.ICE_FREEZE_DURATION_MS
                break
    
    # Ice ammo (gives ice bullets)
    if state.ice_ammo_spawn:
        for player in players:
            if player["health"] <= 0:
                continue
            if player["rect"].colliderect(state.ice_ammo):
                state.ice_ammo_spawn = False
                state.ice_ammo_counter = 0
                player["ice_bullet_until"] = current_time + config.ICE_BULLET_DURATION_MS
                assets.Sounds.ice_bullet_shoot.play()
                break
    
    # Lightning (speed boost)
    if state.lightning_spawn:
        for player in players:
            if player["health"] <= 0:
                continue
            if player["rect"].colliderect(state.lightning):
                state.lightning_spawn = False
                state.lightning_counter = 0
                player["velocity"] = max(config.BASE_VELOCITY, math.ceil(config.BASE_VELOCITY * config.LIGHTNING_SPEED_MULTIPLIER))
                assets.Sounds.lightning.play()
                break
    
    # Shield
    if state.shield_spawn:
        for player in players:
            if player["health"] <= 0:
                continue
            if player["rect"].colliderect(state.shield):
                state.shield_spawn = False
                state.shield_counter = 0
                player["shield_hp"] = config.SHIELD_HP
                break


# =============================================================================
# BLACKHOLE EFFECTS
# =============================================================================

def apply_blackhole_pull(state: PowerUpState, players: list) -> None:
    """
    Apply gravitational pull from blackhole to all players.
    
    Args:
        state: Current power-up state
        players: List of all players
    """
    if not config.BLACKHOLE_ENABLED or not state.blackhole_spawn:
        return
    
    bh_center_x = state.blackhole.x + state.blackhole.width / 2
    bh_center_y = state.blackhole.y + state.blackhole.height / 2
    
    for player in players:
        if player["health"] <= 0 or player.get("dead"):
            continue
        
        # Calculate distance to blackhole center
        px = player["rect"].x + player["rect"].width / 2
        py = player["rect"].y + player["rect"].height / 2
        dx = bh_center_x - px
        dy = bh_center_y - py
        dist = max(1, (dx ** 2 + dy ** 2) ** 0.5)
        
        if dist <= config.BLACKHOLE_PULL_RADIUS:
            # Calculate pull force
            if dist <= config.BLACKHOLE_LOCK_RADIUS:
                force = config.BLACKHOLE_LOCK_FORCE
            else:
                force = config.BLACKHOLE_PULL_BASE * (config.BLACKHOLE_PULL_RADIUS / dist)
                force = min(force, config.BLACKHOLE_LOCK_FORCE)
            
            # Apply pull
            pull_x = (dx / dist) * force
            pull_y = (dy / dist) * force
            step_x = int(round(pull_x))
            step_y = int(round(pull_y))
            
            if step_x == 0 and abs(dx) > 1:
                step_x = 1 if dx > 0 else -1
            if step_y == 0 and abs(dy) > 1:
                step_y = 1 if dy > 0 else -1
            
            # Update player position (clamped to screen)
            player["rect"].x = max(0, min(display.SCREEN_WIDTH - player["rect"].width, player["rect"].x + step_x))
            player["rect"].y = max(0, min(display.SCREEN_HEIGHT - player["rect"].height, player["rect"].y + step_y))
