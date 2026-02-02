"""
Menu systems.

This module handles the main menu, settings menu, and other UI screens.
"""

import pygame
from . import config
from . import display
from . import assets


# =============================================================================
# SETTINGS MENU
# =============================================================================

def run_settings_menu() -> bool:
    """
    Run the settings menu for changing music and other options.
    
    Returns:
        True if returning to main menu, False if quitting
    """
    # Build options: music tracks + back
    options = []
    for i, name in enumerate(assets.Music.get_track_names()):
        options.append(("music", i, name))
    options.append(("back", -1, "BACK"))
    
    selected = 0
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return True  # Go back to main menu
                
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(options)
                    assets.Sounds.menu_select.play()
                
                if event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(options)
                    assets.Sounds.menu_select.play()
                
                if event.key == pygame.K_RETURN:
                    option_type, idx, _ = options[selected]
                    if option_type == "back":
                        return True
                    elif option_type == "music":
                        assets.Music.change_track(idx)
                        assets.Sounds.start.play()
        
        # Draw settings menu
        display.window.blit(assets.BACKGROUND, (0, 0))
        
        # Title
        title = display.MENU_FONT.render("SETTINGS", True, config.WHITE)
        display.window.blit(
            title,
            (display.SCREEN_WIDTH // 2 - title.get_width() // 2, int(display.SCREEN_HEIGHT * 0.08))
        )
        
        # Subtitle
        subtitle = display.SMALL_FONT.render("Select Music Track:", True, (180, 180, 180))
        display.window.blit(
            subtitle,
            (display.SCREEN_WIDTH // 2 - subtitle.get_width() // 2, int(display.SCREEN_HEIGHT * 0.20))
        )
        
        # Options
        menu_start_y = int(display.SCREEN_HEIGHT * 0.30)
        menu_spacing = int(80 * display.FONT_SCALE)
        
        for idx, (option_type, track_idx, name) in enumerate(options):
            is_selected = idx == selected
            
            # Show markers for currently playing track
            if option_type == "music" and track_idx == assets.Music.selected_index:
                prefix = "> "
                suffix = " <"
            else:
                prefix = ""
                suffix = ""
            
            display_text = f"{prefix}{name}{suffix}"
            
            # Determine color
            if option_type == "music" and track_idx == assets.Music.selected_index:
                color = config.GREEN if is_selected else (0, 200, 0)
            else:
                color = config.WHITE if is_selected else (120, 120, 120)
            
            text = display.SETTINGS_FONT.render(display_text, True, color)
            text_x = display.SCREEN_WIDTH // 2 - text.get_width() // 2
            text_y = menu_start_y + idx * menu_spacing
            display.window.blit(text, (text_x, text_y))
        
        # Instructions
        instructions = display.SMALL_FONT.render(
            "UP/DOWN to navigate, ENTER to select, ESC to go back",
            True,
            (100, 100, 100)
        )
        display.window.blit(
            instructions,
            (display.SCREEN_WIDTH // 2 - instructions.get_width() // 2,
             display.SCREEN_HEIGHT - int(80 * display.FONT_SCALE))
        )
        
        pygame.display.update()


# =============================================================================
# MAIN MENU
# =============================================================================

def run_main_menu() -> str:
    """
    Run the main menu.
    
    Returns:
        Selected game mode ("1v1", "2v2") or None if quitting
    """
    options = ["1v1", "2v2", "SETTINGS", "EXIT"]
    selected = 0
    
    # Start background music
    assets.Music.start()
    
    # Get menu ship sprites
    menu_ship_yellow, menu_ship_red = assets.Sprites.get_menu_ships()
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return None
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    return None
                
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(options)
                    assets.Sounds.menu_select.play()
                
                if event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(options)
                    assets.Sounds.menu_select.play()
                
                if event.key == pygame.K_RETURN:
                    choice = options[selected]
                    
                    if choice == "EXIT":
                        pygame.quit()
                        return None
                    
                    if choice == "SETTINGS":
                        assets.Sounds.menu_select.play()
                        result = run_settings_menu()
                        if not result:
                            return None  # User quit from settings
                        continue  # Stay in main menu after settings
                    
                    # Game mode selected
                    assets.Sounds.start.play()
                    return choice
        
        # Draw main menu
        display.window.blit(assets.BACKGROUND, (0, 0))
        
        menu_start_y = int(display.SCREEN_HEIGHT * 0.17)
        menu_spacing = int(120 * display.FONT_SCALE)
        ship_offset_x = int(200 * display.FONT_SCALE)
        ship_offset_y = int(30 * display.FONT_SCALE)
        
        for idx, option in enumerate(options):
            is_selected = idx == selected
            color = config.WHITE if is_selected else (120, 120, 120)
            text = display.MENU_FONT.render(option, True, color)
            text_x = display.SCREEN_WIDTH // 2 - text.get_width() // 2
            text_y = menu_start_y + idx * menu_spacing
            display.window.blit(text, (text_x, text_y))
            
            # Show ships next to selected option
            if is_selected:
                display.window.blit(
                    menu_ship_yellow,
                    (text_x - ship_offset_x, text_y - ship_offset_y)
                )
                display.window.blit(
                    menu_ship_red,
                    (text_x + text.get_width() + int(80 * display.FONT_SCALE), text_y - ship_offset_y)
                )
        
        pygame.display.update()
