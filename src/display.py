"""
Display and window management.

This module handles pygame initialization, window creation, and font management.
"""

import pygame
from . import config

# Initialize pygame modules
pygame.init()
pygame.font.init()
pygame.mixer.init()

# Get native screen resolution for fullscreen
_display_info = pygame.display.Info()
SCREEN_WIDTH = _display_info.current_w
SCREEN_HEIGHT = _display_info.current_h

# Create the game window
window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption(config.GAME_TITLE)

# Calculate font scale based on screen height (designed for 700 height)
FONT_SCALE = SCREEN_HEIGHT / 700

# Calculate playfield margin
PLAYFIELD_MARGIN = int(50 * FONT_SCALE)

# Calculate proportional start positions based on screen size
START_MARGIN_X = int(SCREEN_WIDTH * 0.10)  # 10% from edge
END_MARGIN_X = SCREEN_WIDTH - int(SCREEN_WIDTH * 0.10)

# Border in the middle of the screen
BORDER = pygame.Rect(SCREEN_WIDTH // 2 - 5, 0, 10, SCREEN_HEIGHT)

# =============================================================================
# FONTS
# =============================================================================

def create_font(size: int) -> pygame.font.Font:
    """Create a scaled font."""
    return pygame.font.SysFont('comicsans', int(size * FONT_SCALE))

# Pre-created fonts for common use
MENU_FONT = create_font(100)
HEALTH_FONT = create_font(40)
WINNER_FONT = create_font(100)
SETTINGS_FONT = create_font(60)
SMALL_FONT = create_font(40)

# =============================================================================
# CALCULATED DIMENSIONS
# =============================================================================

# Laser dimensions depend on screen width
LASER_RENDER_WIDTH = SCREEN_WIDTH
LASER_HIT_WIDTH = SCREEN_WIDTH - 200
