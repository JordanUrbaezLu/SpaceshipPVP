"""
Asset loading and management.

This module handles loading and scaling of all game assets including
images, sounds, and music tracks.
"""

import os
import pygame
from . import config
from . import display

# =============================================================================
# ASSET PATHS
# =============================================================================

ASSETS_DIR = 'Assets'

def asset_path(filename: str) -> str:
    """Get the full path to an asset file."""
    return os.path.join(ASSETS_DIR, filename)

# =============================================================================
# SOUND EFFECTS
# =============================================================================

class Sounds:
    """Container for all sound effects."""
    
    # Bullet sounds
    bullet_hit = pygame.mixer.Sound(asset_path('Grenade+1.mp3'))
    bullet_fire = pygame.mixer.Sound(asset_path('Gun+Silencer.mp3'))
    
    # Fireball sounds
    fireball_hit = pygame.mixer.Sound(asset_path('ExplosionHit.mp3'))
    fireball_shot = pygame.mixer.Sound(asset_path('FireShot.mp3'))
    
    # Ice bullet sounds
    ice_bullet_shoot = pygame.mixer.Sound(asset_path('IceBulletShoot.wav'))
    ice_bullet_hit = pygame.mixer.Sound(asset_path('IceBulletHit.wav'))
    
    # Laser sounds
    laser = pygame.mixer.Sound(asset_path('Laser.mp3'))
    beam_hit = pygame.mixer.Sound(asset_path('BEAM_HIT.mp3'))
    
    # Power-up sounds
    health_grab = pygame.mixer.Sound(asset_path('Health.wav'))
    freeze = pygame.mixer.Sound(asset_path('Freeze.mp3'))
    lightning = pygame.mixer.Sound(asset_path('Lightning.mp3'))
    shield_hit = pygame.mixer.Sound(asset_path('Shield.mp3'))
    
    # Menu sounds
    menu_select = pygame.mixer.Sound(asset_path('MenuSound.mp3'))
    start = pygame.mixer.Sound(asset_path('Start.mp3'))
    
    # Calculated values
    freeze_half_ms = max(1, int(freeze.get_length() * 500))

# =============================================================================
# MUSIC TRACKS
# =============================================================================

class Music:
    """Container for music track management."""
    
    tracks: list = []  # List of (name, sound) tuples
    selected_index: int = 0
    current_track: pygame.mixer.Sound = None
    
    @classmethod
    def load_tracks(cls):
        """Load all game music tracks from the Assets folder."""
        cls.tracks = []
        for name in os.listdir(ASSETS_DIR):
            lower = name.lower()
            if lower.startswith('gamemusic') and lower.endswith('.mp3'):
                display_name = name.replace('.mp3', '').replace('_', ' ')
                sound = pygame.mixer.Sound(asset_path(name))
                cls.tracks.append((display_name, sound))
        
        if not cls.tracks:
            cls.tracks.append(('GameMusic', pygame.mixer.Sound(asset_path('GameMusic.mp3'))))
        
        # Sort by name for consistent ordering
        cls.tracks.sort(key=lambda x: x[0])
    
    @classmethod
    def start(cls, force_new: bool = False):
        """Start playing the selected music track."""
        if force_new and cls.current_track is not None:
            cls.current_track.stop()
            cls.current_track = None
        
        if cls.current_track is not None:
            return
        
        _, sound = cls.tracks[cls.selected_index]
        cls.current_track = sound
        cls.current_track.set_volume(config.GAME_MUSIC_VOLUME)
        cls.current_track.play(-1)
    
    @classmethod
    def change_track(cls, new_index: int):
        """Change to a different music track immediately."""
        if new_index < 0 or new_index >= len(cls.tracks):
            return
        
        cls.selected_index = new_index
        if cls.current_track is not None:
            cls.current_track.stop()
            cls.current_track = None
        cls.start()
    
    @classmethod
    def get_track_names(cls) -> list:
        """Get list of track names."""
        return [name for name, _ in cls.tracks]

# Load music tracks on import
Music.load_tracks()

# =============================================================================
# IMAGE LOADING HELPERS
# =============================================================================

def load_image(filename: str) -> pygame.Surface:
    """Load an image from the Assets folder."""
    return pygame.image.load(asset_path(filename))

def load_and_scale(filename: str, width: int, height: int) -> pygame.Surface:
    """Load an image and scale it to the specified dimensions."""
    image = load_image(filename)
    return pygame.transform.scale(image, (width, height))

def load_scale_rotate(filename: str, width: int, height: int, angle: float) -> pygame.Surface:
    """Load an image, scale it, and rotate it."""
    image = load_image(filename)
    scaled = pygame.transform.scale(image, (width, height))
    return pygame.transform.rotate(scaled, angle)

# =============================================================================
# SPRITE IMAGES
# =============================================================================

class Sprites:
    """Container for all game sprites."""
    
    # Spaceship sprites
    _yellow_ship_image = load_image('spaceship_yellow.png')
    _red_ship_image = load_image('spaceship_red.png')
    
    yellow_spaceship = load_scale_rotate(
        'spaceship_yellow.png',
        config.SHIP_RENDER_WIDTH,
        config.SHIP_RENDER_HEIGHT,
        90
    )
    
    red_spaceship = load_scale_rotate(
        'spaceship_red.png',
        config.SHIP_RENDER_WIDTH,
        config.SHIP_RENDER_HEIGHT,
        270
    )
    
    # Power-up sprites
    health = load_and_scale('Health.png', config.HEALTH_RENDER_WIDTH, config.HEALTH_RENDER_HEIGHT)
    flame_beam = load_and_scale('FlameBeam.png', config.FLAME_RENDER_WIDTH, config.FLAME_RENDER_HEIGHT)
    ice_cube = load_and_scale('IceCube.png', config.ICE_RENDER_WIDTH, config.ICE_RENDER_HEIGHT)
    lightning = load_and_scale('Lightning.png', config.LIGHTNING_RENDER_WIDTH, config.LIGHTNING_RENDER_HEIGHT)
    shield = load_and_scale('Shield.png', config.SHIELD_RENDER_WIDTH, config.SHIELD_RENDER_HEIGHT)
    shield_overlay = load_and_scale('Shield.png', config.SHIELD_OVERLAY_WIDTH, config.SHIELD_OVERLAY_HEIGHT)
    
    # Projectile sprites
    fireball = load_and_scale('FireBall.png', config.FIREBALL_RENDER_WIDTH, config.FIREBALL_RENDER_HEIGHT)
    ice_bullet = load_and_scale('IceBullet.png', config.ICE_BULLET_RENDER_WIDTH, config.ICE_BULLET_RENDER_HEIGHT)
    ice_ammo_pickup = load_and_scale('IceBullet.png', config.ICE_AMMO_RENDER_WIDTH, config.ICE_AMMO_RENDER_HEIGHT)
    
    # Effects
    frozen = load_and_scale('Frozen.png', 150, 150)
    laser_beam_image = load_image('LaserBeam.png')
    
    # Background
    @staticmethod
    def get_background() -> pygame.Surface:
        """Get the background scaled to screen size."""
        return pygame.transform.scale(
            load_image('BlackHole.jpg'),
            (display.SCREEN_WIDTH, display.SCREEN_HEIGHT)
        )
    
    # Blackhole (with fallback for different file extensions)
    @staticmethod
    def get_blackhole() -> pygame.Surface:
        if os.path.exists(asset_path('BlackHole.jpeg')):
            img = load_image('BlackHole.jpeg')
        else:
            img = load_image('BlackHole.jpg')
        return pygame.transform.scale(img, (config.BLACKHOLE_RENDER_WIDTH, config.BLACKHOLE_RENDER_HEIGHT))
    
    # Menu ship sprites (scaled for menu display)
    @classmethod
    def get_menu_ships(cls) -> tuple:
        """Get scaled ship sprites for the menu."""
        menu_scale = int(3 * display.FONT_SCALE)
        yellow = pygame.transform.rotate(
            pygame.transform.scale(
                cls._yellow_ship_image,
                (config.SPACESHIP_WIDTH * menu_scale, config.SPACESHIP_HEIGHT * menu_scale)
            ),
            90
        )
        red = pygame.transform.rotate(
            pygame.transform.scale(
                cls._red_ship_image,
                (config.SPACESHIP_WIDTH * menu_scale, config.SPACESHIP_HEIGHT * menu_scale)
            ),
            270
        )
        return yellow, red

# Pre-load background and blackhole
BACKGROUND = Sprites.get_background()
BLACKHOLE_SPRITE = Sprites.get_blackhole()
