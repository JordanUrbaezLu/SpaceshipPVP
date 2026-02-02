"""
Game configuration and constants.

This module contains all game settings, dimensions, speeds, and other constants.
Centralizing these values makes it easy to tune game balance and behavior.
"""

import pygame

# =============================================================================
# DISPLAY SETTINGS
# =============================================================================

FPS = 60
GAME_TITLE = "SPACE BATTLE 1v1!"

# =============================================================================
# COLORS
# =============================================================================

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
DARK_GREY = (50, 50, 50)
HITBOX_COLOR = (255, 0, 255)

# =============================================================================
# DEBUG SETTINGS
# =============================================================================

SHOW_HITBOXES = True

# =============================================================================
# PLAYER SETTINGS
# =============================================================================

MAX_HEALTH = 500
BASE_VELOCITY = 5
LIGHTNING_SPEED_MULTIPLIER = 1.6

# Ship dimensions
SPACESHIP_WIDTH = 55
SPACESHIP_HEIGHT = 40
SHIP_RENDER_WIDTH = 55
SHIP_RENDER_HEIGHT = 40
SHIP_COLLISION_WIDTH = 55
SHIP_COLLISION_HEIGHT = 50

# =============================================================================
# PROJECTILE SETTINGS
# =============================================================================

# Regular bullets
BASE_BULLET_VELOCITY = 16
BULLET_SPEED_MULTIPLIER = 1.2
BULLET_VELOCITY = int(BASE_BULLET_VELOCITY * BULLET_SPEED_MULTIPLIER)
MAX_BULLETS = 2
BULLET_DAMAGE = 15
BULLET_WIDTH = 10
BULLET_HEIGHT = 5

# Ice bullets (power-up replacement for regular bullets)
ICE_BULLET_DAMAGE = 7  # Half of regular bullet damage
ICE_BULLET_VELOCITY = int(BULLET_VELOCITY * 1.5)  # 1.5x faster
MAX_ICE_BULLETS = 3  # Can shoot 3 at a time
ICE_BULLET_RENDER_WIDTH = 30
ICE_BULLET_RENDER_HEIGHT = 30
ICE_BULLET_HIT_WIDTH = 20
ICE_BULLET_HIT_HEIGHT = 20
ICE_BULLET_DURATION_MS = 8000  # Power-up lasts 8 seconds

# Fireballs
FIREBALL_DAMAGE = 50
FIREBALL_RENDER_WIDTH = 100
FIREBALL_RENDER_HEIGHT = 80
FIREBALL_HIT_WIDTH = 80
FIREBALL_HIT_HEIGHT = 80

# Laser beam
LASER_DAMAGE = 2
LASER_DURATION_TICKS = 160
LASER_RENDER_HEIGHT = 120
LASER_HIT_HEIGHT = 60

# =============================================================================
# POWER-UP SETTINGS
# =============================================================================

# Health power-up
HEALTH_RESTORE_AMOUNT = 75
HEALTH_RENDER_WIDTH = 40
HEALTH_RENDER_HEIGHT = 40
HEALTH_HIT_WIDTH = 40
HEALTH_HIT_HEIGHT = 40

# Ice freeze power-up
ICE_RENDER_WIDTH = 100
ICE_RENDER_HEIGHT = 100
ICE_HIT_WIDTH = 100
ICE_HIT_HEIGHT = 100
ICE_FREEZE_DURATION_MS = 900

# Ice ammo power-up
ICE_AMMO_RENDER_WIDTH = 50
ICE_AMMO_RENDER_HEIGHT = 50
ICE_AMMO_HIT_WIDTH = 50
ICE_AMMO_HIT_HEIGHT = 50

# Lightning power-up
LIGHTNING_RENDER_WIDTH = 100
LIGHTNING_RENDER_HEIGHT = 100
LIGHTNING_HIT_WIDTH = 100
LIGHTNING_HIT_HEIGHT = 100

# Flame beam power-up
FLAME_RENDER_WIDTH = 180
FLAME_RENDER_HEIGHT = 180
FLAME_HIT_WIDTH = 130
FLAME_HIT_HEIGHT = 130

# Shield power-up
SHIELD_HP = 100
SHIELD_RENDER_WIDTH = 90
SHIELD_RENDER_HEIGHT = 90
SHIELD_HIT_WIDTH = 90
SHIELD_HIT_HEIGHT = 90
SHIELD_OVERLAY_WIDTH = 80
SHIELD_OVERLAY_HEIGHT = 80

# =============================================================================
# BLACKHOLE SETTINGS (Disabled by default)
# =============================================================================

BLACKHOLE_ENABLED = False
BLACKHOLE_RENDER_WIDTH = 140
BLACKHOLE_RENDER_HEIGHT = 140
BLACKHOLE_HIT_WIDTH = 100
BLACKHOLE_HIT_HEIGHT = 100
BLACKHOLE_PULL_BASE = 0.4
BLACKHOLE_PULL_RADIUS = 350
BLACKHOLE_LOCK_RADIUS = 80
BLACKHOLE_LOCK_FORCE = 6
BLACKHOLE_DURATION_TICKS = 200
BLACKHOLE_INTERVAL_MIN = 500
BLACKHOLE_INTERVAL_MAX = 900

# =============================================================================
# SPAWN TIMING SETTINGS
# =============================================================================

# Multiplier for spawn rates (lower = slower spawns)
SPAWN_RATE_MULTIPLIER = 0.5

# Spawn intervals (in game ticks, before multiplier)
HEALTH_SPAWN_MIN = 200
HEALTH_SPAWN_MAX = 400
FLAME_SPAWN_MIN = 500
FLAME_SPAWN_MAX = 1000
ICE_SPAWN_MIN = 300
ICE_SPAWN_MAX = 600
ICE_AMMO_SPAWN_MIN = 400
ICE_AMMO_SPAWN_MAX = 700
LIGHTNING_SPAWN_MIN = 400
LIGHTNING_SPAWN_MAX = 800
SHIELD_SPAWN_MIN = 600
SHIELD_SPAWN_MAX = 1000

# =============================================================================
# AUDIO SETTINGS
# =============================================================================

GAME_MUSIC_VOLUME = 0.4

# =============================================================================
# KEY BINDINGS
# =============================================================================

# Special keys that need key_code lookup
KEY_BACKTICK = pygame.key.key_code('`')
KEY_QUOTE = pygame.key.key_code("'")

# 1v1 Mode controls
CONTROLS_1V1_P1 = {
    "up": pygame.K_w,
    "left": pygame.K_a,
    "down": pygame.K_s,
    "right": pygame.K_d,
    "shoot": pygame.K_1,
    "fireball": pygame.K_2
}

CONTROLS_1V1_P2 = {
    "up": pygame.K_UP,
    "left": pygame.K_LEFT,
    "down": pygame.K_DOWN,
    "right": pygame.K_RIGHT,
    "shoot": pygame.K_MINUS,
    "fireball": pygame.K_EQUALS
}

# 2v2 Mode controls
CONTROLS_2V2_P1 = {
    "up": pygame.K_2,
    "left": pygame.K_q,
    "down": pygame.K_w,
    "right": pygame.K_e,
    "shoot": pygame.K_1,
    "fireball": KEY_BACKTICK
}

CONTROLS_2V2_P2 = {
    "up": pygame.K_0,
    "left": pygame.K_i,
    "down": pygame.K_o,
    "right": pygame.K_p,
    "shoot": pygame.K_MINUS,
    "fireball": pygame.K_EQUALS
}

CONTROLS_2V2_P3 = {
    "up": pygame.K_d,
    "left": pygame.K_z,
    "down": pygame.K_x,
    "right": pygame.K_c,
    "shoot": pygame.K_s,
    "fireball": pygame.K_a
}

CONTROLS_2V2_P4 = {
    "up": pygame.K_l,
    "left": pygame.K_COMMA,
    "down": pygame.K_PERIOD,
    "right": pygame.K_SLASH,
    "shoot": pygame.K_SEMICOLON,
    "fireball": KEY_QUOTE
}

# =============================================================================
# PYGAME CUSTOM EVENTS
# =============================================================================

PLAYER_HIT = pygame.USEREVENT + 1
PLAYER_FIRE_HIT = pygame.USEREVENT + 2
PLAYER_HEALTH_GRAB = pygame.USEREVENT + 3
PLAYER_FLAME_GRAB = pygame.USEREVENT + 4
LASER_HIT = pygame.USEREVENT + 5
PLAYER_ICE_GRAB = pygame.USEREVENT + 6
PLAYER_LIGHTNING_GRAB = pygame.USEREVENT + 7
PLAYER_SHIELD_GRAB = pygame.USEREVENT + 8
