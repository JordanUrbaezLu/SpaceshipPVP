"""
Projectile management.

This module handles creation and movement of bullets, fireballs, ice bullets, and laser beams.
"""

import pygame
from . import config
from . import display
from . import assets
from . import player as player_module


# =============================================================================
# PROJECTILE CREATION
# =============================================================================

def create_bullet(player: dict) -> pygame.Rect:
    """
    Create a regular bullet for a player.
    
    Args:
        player: Player state dictionary
    
    Returns:
        Bullet rectangle
    """
    if player["direction"] == "right":
        return pygame.Rect(
            player["rect"].x + player["rect"].width,
            player["rect"].y + player["rect"].height // 2 - config.BULLET_HEIGHT // 2,
            config.BULLET_WIDTH,
            config.BULLET_HEIGHT
        )
    else:
        return pygame.Rect(
            player["rect"].x - config.BULLET_WIDTH,
            player["rect"].y + player["rect"].height // 2 - config.BULLET_HEIGHT // 2,
            config.BULLET_WIDTH,
            config.BULLET_HEIGHT
        )


def create_fireball(player: dict) -> pygame.Rect:
    """
    Create a fireball for a player.
    
    Args:
        player: Player state dictionary
    
    Returns:
        Fireball rectangle
    """
    if player["direction"] == "right":
        return pygame.Rect(
            player["rect"].x + player["rect"].width,
            player["rect"].y + player["rect"].height // 2 - config.FIREBALL_HIT_HEIGHT // 2,
            config.FIREBALL_HIT_WIDTH,
            config.FIREBALL_HIT_HEIGHT
        )
    else:
        return pygame.Rect(
            player["rect"].x - config.FIREBALL_HIT_WIDTH,
            player["rect"].y + player["rect"].height // 2 - config.FIREBALL_HIT_HEIGHT // 2,
            config.FIREBALL_HIT_WIDTH,
            config.FIREBALL_HIT_HEIGHT
        )


def create_ice_bullet(player: dict) -> pygame.Rect:
    """
    Create an ice bullet for a player.
    
    Args:
        player: Player state dictionary
    
    Returns:
        Ice bullet rectangle
    """
    if player["direction"] == "right":
        return pygame.Rect(
            player["rect"].x + player["rect"].width,
            player["rect"].y + player["rect"].height // 2 - config.ICE_BULLET_HIT_HEIGHT // 2,
            config.ICE_BULLET_HIT_WIDTH,
            config.ICE_BULLET_HIT_HEIGHT
        )
    else:
        return pygame.Rect(
            player["rect"].x - config.ICE_BULLET_HIT_WIDTH,
            player["rect"].y + player["rect"].height // 2 - config.ICE_BULLET_HIT_HEIGHT // 2,
            config.ICE_BULLET_HIT_WIDTH,
            config.ICE_BULLET_HIT_HEIGHT
        )


# =============================================================================
# SHOOTING LOGIC
# =============================================================================

def try_shoot(player: dict, current_time: int) -> bool:
    """
    Attempt to fire a bullet/ice bullet for a player.
    
    Args:
        player: Player state dictionary
        current_time: Current game time
    
    Returns:
        True if a shot was fired
    """
    has_ice = player_module.has_ice_bullets(player, current_time)
    
    if has_ice:
        if len(player["ice_bullets"]) < config.MAX_ICE_BULLETS:
            bullet = create_ice_bullet(player)
            player["ice_bullets"].append(bullet)
            assets.Sounds.ice_bullet_shoot.play()
            return True
    else:
        if len(player["bullets"]) < config.MAX_BULLETS:
            bullet = create_bullet(player)
            player["bullets"].append(bullet)
            assets.Sounds.bullet_fire.play()
            return True
    
    return False


def try_shoot_fireball(player: dict) -> bool:
    """
    Attempt to fire a fireball for a player.
    
    Args:
        player: Player state dictionary
    
    Returns:
        True if a fireball was fired
    """
    if len(player["fireballs"]) < 1:
        fireball = create_fireball(player)
        player["fireballs"].append(fireball)
        assets.Sounds.fireball_shot.play()
        return True
    return False


# =============================================================================
# PROJECTILE MOVEMENT AND COLLISION
# =============================================================================

def update_projectiles(players: list, laser_info: dict) -> None:
    """
    Update all projectiles: movement, collision detection, and damage.
    
    Args:
        players: List of all players
        laser_info: Laser beam state dictionary
    """
    half_bullet_speed = max(1, int(config.BULLET_VELOCITY / 2))
    
    for shooter in players:
        # Clear projectiles for dead players
        if shooter["health"] <= 0:
            shooter["bullets"].clear()
            shooter["fireballs"].clear()
            shooter["ice_bullets"].clear()
            continue
        
        # Calculate movement deltas based on direction
        direction = shooter["direction"]
        bullet_delta = config.BULLET_VELOCITY if direction == "right" else -config.BULLET_VELOCITY
        fire_delta = half_bullet_speed if direction == "right" else -half_bullet_speed
        ice_delta = config.ICE_BULLET_VELOCITY if direction == "right" else -config.ICE_BULLET_VELOCITY
        
        # Update regular bullets
        _update_bullets(shooter, players, bullet_delta)
        
        # Update fireballs
        _update_fireballs(shooter, players, fire_delta)
        
        # Update ice bullets
        _update_ice_bullets(shooter, players, ice_delta)
    
    # Update laser damage
    _update_laser(players, laser_info)


def _update_bullets(shooter: dict, players: list, delta: int) -> None:
    """Update regular bullets for a shooter."""
    for bullet in shooter["bullets"][:]:
        bullet.x += delta
        
        # Remove off-screen bullets
        if bullet.x < -20 or bullet.x > display.SCREEN_WIDTH + 20:
            shooter["bullets"].remove(bullet)
            continue
        
        # Check for hits
        for target in players:
            if target is shooter or target["health"] <= 0:
                continue
            if not player_module.is_enemy(shooter, target):
                continue
            if target["rect"].colliderect(bullet):
                player_module.apply_damage(target, config.BULLET_DAMAGE)
                assets.Sounds.bullet_hit.play()
                shooter["bullets"].remove(bullet)
                break


def _update_fireballs(shooter: dict, players: list, delta: int) -> None:
    """Update fireballs for a shooter."""
    for fireball in shooter["fireballs"][:]:
        fireball.x += delta
        
        # Remove off-screen fireballs
        if fireball.x < -100 or fireball.x > display.SCREEN_WIDTH + 100:
            shooter["fireballs"].remove(fireball)
            continue
        
        # Check for hits
        for target in players:
            if target is shooter or target["health"] <= 0:
                continue
            if not player_module.is_enemy(shooter, target):
                continue
            if target["rect"].colliderect(fireball):
                player_module.apply_damage(target, config.FIREBALL_DAMAGE)
                assets.Sounds.fireball_hit.play()
                shooter["fireballs"].remove(fireball)
                break


def _update_ice_bullets(shooter: dict, players: list, delta: int) -> None:
    """Update ice bullets for a shooter."""
    for bullet in shooter["ice_bullets"][:]:
        bullet.x += delta
        
        # Remove off-screen bullets
        if bullet.x < -50 or bullet.x > display.SCREEN_WIDTH + 50:
            shooter["ice_bullets"].remove(bullet)
            continue
        
        # Check for hits
        for target in players:
            if target is shooter or target["health"] <= 0:
                continue
            if not player_module.is_enemy(shooter, target):
                continue
            if target["rect"].colliderect(bullet):
                player_module.apply_damage(target, config.ICE_BULLET_DAMAGE)
                assets.Sounds.ice_bullet_hit.play()
                shooter["ice_bullets"].remove(bullet)
                break


def _update_laser(players: list, laser_info: dict) -> None:
    """Update laser beam damage."""
    if laser_info["player_id"] is None:
        return
    
    shooter = next(
        (p for p in players if p["id"] == laser_info["player_id"] and p["health"] > 0),
        None
    )
    
    if shooter is None:
        return
    
    # Calculate beam hitbox
    beam_y = shooter["rect"].y + shooter["rect"].height // 2 - config.LASER_HIT_HEIGHT // 2
    
    if shooter["direction"] == "right":
        beam_rect = pygame.Rect(shooter["rect"].x, beam_y, display.LASER_HIT_WIDTH, config.LASER_HIT_HEIGHT)
    else:
        beam_rect = pygame.Rect(shooter["rect"].x - display.LASER_HIT_WIDTH, beam_y, display.LASER_HIT_WIDTH, config.LASER_HIT_HEIGHT)
    
    # Apply damage to enemies in the beam
    for target in players:
        if target is shooter or target["health"] <= 0:
            continue
        if not player_module.is_enemy(shooter, target):
            continue
        if target["rect"].colliderect(beam_rect):
            player_module.apply_damage(target, config.LASER_DAMAGE)
            assets.Sounds.beam_hit.play()
