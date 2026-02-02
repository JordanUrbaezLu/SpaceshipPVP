"""
Rendering and drawing functions.

This module handles all visual rendering including the game world,
players, projectiles, power-ups, and UI elements.
"""

import pygame
from . import config
from . import display
from . import assets


# =============================================================================
# UI RENDERING
# =============================================================================

def draw_health_bars(players: list) -> None:
    """
    Draw health bars for all alive players.
    
    Args:
        players: List of all players
    """
    bar_width = int(display.SCREEN_WIDTH * 0.20)
    bar_height = 15
    spacing = 8
    
    positions = [
        (10, 10),
        (display.SCREEN_WIDTH - bar_width - 10, 10),
        (10, 10 + bar_height + spacing),
        (display.SCREEN_WIDTH - bar_width - 10, 10 + bar_height + spacing)
    ]
    
    for idx, player in enumerate(players):
        if player["health"] <= 0:
            continue
        
        x, y = positions[idx % len(positions)]
        current = max(0, player["health"])
        
        # Background bar
        pygame.draw.rect(display.window, config.DARK_GREY, (x, y, bar_width, bar_height))
        
        # Health fill
        fill_width = int(bar_width * (current / config.MAX_HEALTH))
        pygame.draw.rect(display.window, config.GREEN, (x, y, fill_width, bar_height))


def draw_winner(text: str) -> None:
    """
    Draw the winner announcement screen.
    
    Args:
        text: Winner text to display
    """
    display.window.blit(assets.BACKGROUND, (0, 0))
    draw_text = display.WINNER_FONT.render(text, True, config.WHITE)
    display.window.blit(
        draw_text,
        (display.SCREEN_WIDTH / 2 - draw_text.get_width() / 2,
         display.SCREEN_HEIGHT / 2 - draw_text.get_height() / 2)
    )
    pygame.display.update()
    pygame.time.delay(3000)


# =============================================================================
# POWER-UP RENDERING
# =============================================================================

def draw_powerup(rect: pygame.Rect, sprite: pygame.Surface, render_width: int, render_height: int) -> None:
    """
    Draw a power-up with proper offset centering.
    
    Args:
        rect: Power-up hitbox rectangle
        sprite: Sprite to draw
        render_width: Width of the sprite
        render_height: Height of the sprite
    """
    offset_x = (rect.width - render_width) // 2
    offset_y = (rect.height - render_height) // 2
    display.window.blit(sprite, (rect.x + offset_x, rect.y + offset_y))
    
    if config.SHOW_HITBOXES:
        pygame.draw.rect(display.window, config.HITBOX_COLOR, rect, 2)


# =============================================================================
# MAIN GAME RENDERING
# =============================================================================

def draw_game(players: list, powerup_state, frozen_map: dict) -> None:
    """
    Draw the entire game state.
    
    Args:
        players: List of all players
        powerup_state: Current power-up state object
        frozen_map: Dictionary mapping player IDs to frozen status
    """
    # Draw background
    display.window.blit(assets.BACKGROUND, (0, 0))
    
    # Draw power-ups
    _draw_powerups(powerup_state)
    
    # Draw laser beam if active
    _draw_laser(players, powerup_state)
    
    # Draw players
    _draw_players(players, frozen_map)
    
    # Draw projectiles
    _draw_projectiles(players)
    
    # Draw UI
    draw_health_bars(players)
    
    pygame.display.update()


def _draw_powerups(state) -> None:
    """Draw all active power-ups."""
    if state.ice_ammo_spawn:
        draw_powerup(
            state.ice_ammo,
            assets.Sprites.ice_ammo_pickup,
            config.ICE_AMMO_RENDER_WIDTH,
            config.ICE_AMMO_RENDER_HEIGHT
        )
    
    if state.ice_spawn:
        draw_powerup(
            state.ice,
            assets.Sprites.ice_cube,
            config.ICE_RENDER_WIDTH,
            config.ICE_RENDER_HEIGHT
        )
    
    if state.lightning_spawn:
        draw_powerup(
            state.lightning,
            assets.Sprites.lightning,
            config.LIGHTNING_RENDER_WIDTH,
            config.LIGHTNING_RENDER_HEIGHT
        )
    
    if state.health_spawn:
        draw_powerup(
            state.health,
            assets.Sprites.health,
            config.HEALTH_RENDER_WIDTH,
            config.HEALTH_RENDER_HEIGHT
        )
    
    if state.flame_spawn:
        draw_powerup(
            state.flame,
            assets.Sprites.flame_beam,
            config.FLAME_RENDER_WIDTH,
            config.FLAME_RENDER_HEIGHT
        )
    
    if state.shield_spawn:
        draw_powerup(
            state.shield,
            assets.Sprites.shield,
            config.SHIELD_RENDER_WIDTH,
            config.SHIELD_RENDER_HEIGHT
        )
    
    if state.blackhole_spawn and config.SHOW_HITBOXES:
        pygame.draw.rect(display.window, config.HITBOX_COLOR, state.blackhole, 2)


def _draw_laser(players: list, state) -> None:
    """Draw the laser beam if active."""
    if state.laser_player_id is None:
        return
    
    shooter = next(
        (p for p in players if p["id"] == state.laser_player_id and p["health"] > 0),
        None
    )
    
    if shooter is None:
        return
    
    beam_y = shooter["rect"].y + shooter["rect"].height // 2 - config.LASER_RENDER_HEIGHT // 2
    
    if shooter["direction"] == "right":
        laser_beam = pygame.transform.scale(
            assets.Sprites.laser_beam_image,
            (display.LASER_RENDER_WIDTH, config.LASER_RENDER_HEIGHT)
        )
        display.window.blit(laser_beam, (shooter["rect"].x + 50, beam_y))
    else:
        laser_beam = pygame.transform.rotate(
            pygame.transform.scale(
                assets.Sprites.laser_beam_image,
                (display.LASER_RENDER_WIDTH, config.LASER_RENDER_HEIGHT)
            ),
            180
        )
        display.window.blit(laser_beam, (shooter["rect"].x - display.LASER_RENDER_WIDTH, beam_y))
    
    # Draw hitbox if enabled
    if config.SHOW_HITBOXES:
        beam_y_hit = shooter["rect"].y + shooter["rect"].height // 2 - config.LASER_HIT_HEIGHT // 2
        if shooter["direction"] == "right":
            beam_rect = pygame.Rect(shooter["rect"].x, beam_y_hit, display.LASER_HIT_WIDTH, config.LASER_HIT_HEIGHT)
        else:
            beam_rect = pygame.Rect(shooter["rect"].x - display.LASER_HIT_WIDTH, beam_y_hit, display.LASER_HIT_WIDTH, config.LASER_HIT_HEIGHT)
        pygame.draw.rect(display.window, config.HITBOX_COLOR, beam_rect, 2)


def _draw_players(players: list, frozen_map: dict) -> None:
    """Draw all players."""
    for player in players:
        if player["health"] <= 0 or player.get("dead"):
            continue
        
        # Draw ship
        display.window.blit(player["image"], (player["rect"].x, player["rect"].y))
        
        # Draw shield overlay if active
        if player.get("shield_hp", 0) > 0:
            overlay_x = player["rect"].x + player["rect"].width // 2 - config.SHIELD_OVERLAY_WIDTH // 2
            overlay_y = player["rect"].y + player["rect"].height // 2 - config.SHIELD_OVERLAY_HEIGHT // 2
            display.window.blit(assets.Sprites.shield_overlay, (overlay_x, overlay_y))
        
        # Draw frozen effect if frozen
        if frozen_map.get(player["id"], False):
            display.window.blit(assets.Sprites.frozen, (player["rect"].x - 50, player["rect"].y - 55))
        
        # Draw hitbox if enabled
        if config.SHOW_HITBOXES:
            pygame.draw.rect(display.window, config.HITBOX_COLOR, player["rect"], 2)


def _draw_projectiles(players: list) -> None:
    """Draw all projectiles for all players."""
    for player in players:
        if player["health"] <= 0 or player.get("dead"):
            continue
        
        # Draw regular bullets
        for bullet in player["bullets"]:
            pygame.draw.rect(display.window, player["color"], bullet)
            if config.SHOW_HITBOXES:
                pygame.draw.rect(display.window, config.HITBOX_COLOR, bullet, 1)
        
        # Draw fireballs
        for fireball in player["fireballs"]:
            offset_x = (fireball.width - config.FIREBALL_RENDER_WIDTH) // 2
            offset_y = (fireball.height - config.FIREBALL_RENDER_HEIGHT) // 2
            display.window.blit(assets.Sprites.fireball, (fireball.x + offset_x, fireball.y + offset_y))
            if config.SHOW_HITBOXES:
                pygame.draw.rect(display.window, config.HITBOX_COLOR, fireball, 2)
        
        # Draw ice bullets
        for bullet in player["ice_bullets"]:
            offset_x = (bullet.width - config.ICE_BULLET_RENDER_WIDTH) // 2
            offset_y = (bullet.height - config.ICE_BULLET_RENDER_HEIGHT) // 2
            display.window.blit(assets.Sprites.ice_bullet, (bullet.x + offset_x, bullet.y + offset_y))
            if config.SHOW_HITBOXES:
                pygame.draw.rect(display.window, config.HITBOX_COLOR, bullet, 2)


# =============================================================================
# TRANSITIONS
# =============================================================================

def fade_to_black(players: list, powerup_state, frozen_map: dict) -> None:
    """
    Fade the screen to black.
    
    Args:
        players: List of all players
        powerup_state: Current power-up state
        frozen_map: Frozen status map
    """
    fader = pygame.Surface((display.SCREEN_WIDTH, display.SCREEN_HEIGHT))
    fader.fill((0, 0, 0))
    
    for alpha in range(0, 300):
        fader.set_alpha(alpha)
        draw_game(players, powerup_state, frozen_map)
        display.window.blit(fader, (0, 0))
        pygame.display.update()
        pygame.time.delay(5)
