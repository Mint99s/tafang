import pygame
import os
from config.settings import *

def generate_assets():
    pygame.init()
    
    # Create images directory if it doesn't exist
    image_dir = os.path.join("assets", "images")
    if not os.path.exists(image_dir):
        os.makedirs(image_dir)
    
    # Generate tower spot image
    spot_surface = pygame.Surface((60, 60), pygame.SRCALPHA)
    pygame.draw.circle(spot_surface, (100, 100, 100, 100), (30, 30), 28)
    pygame.draw.circle(spot_surface, (150, 150, 150, 150), (30, 30), 25)
    pygame.draw.circle(spot_surface, (80, 80, 80, 200), (30, 30), 20)
    pygame.draw.circle(spot_surface, (120, 120, 120, 200), (30, 30), 10)
    pygame.image.save(spot_surface, os.path.join(image_dir, "tower_spot.png"))
    
    # Generate base image
    base_surface = pygame.Surface((60, 60), pygame.SRCALPHA)
    pygame.draw.rect(base_surface, (60, 60, 60), (5, 5, 50, 50))
    pygame.draw.rect(base_surface, (80, 80, 80), (10, 10, 40, 40))
    pygame.draw.rect(base_surface, (200, 50, 50), (20, 20, 20, 20))
    pygame.draw.rect(base_surface, (255, 100, 100), (25, 25, 10, 10))
    pygame.image.save(base_surface, os.path.join(image_dir, "base.png"))
    
    # Generate enemy images
    # Basic enemy
    basic_enemy = pygame.Surface((30, 30), pygame.SRCALPHA)
    pygame.draw.circle(basic_enemy, RED, (15, 15), 14)
    pygame.draw.circle(basic_enemy, (200, 0, 0), (15, 15), 10)
    pygame.draw.circle(basic_enemy, (255, 100, 100), (15, 15), 5)
    pygame.image.save(basic_enemy, os.path.join(image_dir, "enemy_basic.png"))
    
    # Fast enemy
    fast_enemy = pygame.Surface((30, 30), pygame.SRCALPHA)
    pygame.draw.circle(fast_enemy, YELLOW, (15, 15), 14)
    pygame.draw.circle(fast_enemy, (200, 200, 0), (15, 15), 10)
    pygame.draw.circle(fast_enemy, (255, 255, 150), (15, 15), 5)
    # Add speed lines
    pygame.draw.line(fast_enemy, BLACK, (5, 15), (10, 15), 2)
    pygame.draw.line(fast_enemy, BLACK, (5, 10), (10, 10), 2)
    pygame.draw.line(fast_enemy, BLACK, (5, 20), (10, 20), 2)
    pygame.image.save(fast_enemy, os.path.join(image_dir, "enemy_fast.png"))
    
    # Tank enemy
    tank_enemy = pygame.Surface((40, 40), pygame.SRCALPHA)
    pygame.draw.rect(tank_enemy, BROWN, (0, 0, 40, 40))
    pygame.draw.rect(tank_enemy, (100, 50, 10), (5, 5, 30, 30))
    pygame.draw.rect(tank_enemy, (80, 40, 10), (10, 10, 20, 20))
    pygame.draw.rect(tank_enemy, (150, 80, 20), (15, 15, 10, 10))
    pygame.image.save(tank_enemy, os.path.join(image_dir, "enemy_tank.png"))
    
    # Generate tower images
    # Basic tower
    basic_tower = pygame.Surface((50, 50), pygame.SRCALPHA)
    pygame.draw.rect(basic_tower, DARK_GRAY, (10, 30, 30, 20))
    pygame.draw.rect(basic_tower, GRAY, (15, 10, 20, 30))
    pygame.draw.rect(basic_tower, BLUE, (20, 5, 10, 15))
    pygame.draw.circle(basic_tower, (100, 100, 255), (25, 10), 5)
    pygame.image.save(basic_tower, os.path.join(image_dir, "tower_basic.png"))
    
    # Sniper tower
    sniper_tower = pygame.Surface((50, 50), pygame.SRCALPHA)
    pygame.draw.rect(sniper_tower, DARK_GRAY, (10, 30, 30, 20))
    pygame.draw.rect(sniper_tower, GRAY, (15, 15, 20, 25))
    pygame.draw.rect(sniper_tower, GREEN, (22, 0, 6, 20))
    pygame.draw.circle(sniper_tower, (100, 255, 100), (25, 5), 5)
    pygame.image.save(sniper_tower, os.path.join(image_dir, "tower_sniper.png"))
    
    # Rapid tower
    rapid_tower = pygame.Surface((50, 50), pygame.SRCALPHA)
    pygame.draw.rect(rapid_tower, DARK_GRAY, (10, 30, 30, 20))
    pygame.draw.rect(rapid_tower, GRAY, (15, 15, 20, 25))
    pygame.draw.rect(rapid_tower, YELLOW, (18, 5, 14, 15))
    # Add multiple barrels
    pygame.draw.rect(rapid_tower, (255, 255, 100), (20, 0, 3, 10))
    pygame.draw.rect(rapid_tower, (255, 255, 100), (27, 0, 3, 10))
    pygame.image.save(rapid_tower, os.path.join(image_dir, "tower_rapid.png"))
    
    # Generate bullet images
    # Basic bullet
    basic_bullet = pygame.Surface((10, 10), pygame.SRCALPHA)
    pygame.draw.circle(basic_bullet, (255, 150, 0), (5, 5), 4)
    pygame.draw.circle(basic_bullet, (255, 200, 100), (5, 5), 2)
    pygame.image.save(basic_bullet, os.path.join(image_dir, "bullet_basic.png"))
    
    # Sniper bullet
    sniper_bullet = pygame.Surface((12, 12), pygame.SRCALPHA)
    pygame.draw.circle(sniper_bullet, (0, 255, 0), (6, 6), 5)
    pygame.draw.circle(sniper_bullet, (150, 255, 150), (6, 6), 2)
    pygame.image.save(sniper_bullet, os.path.join(image_dir, "bullet_sniper.png"))
    
    # Rapid bullet
    rapid_bullet = pygame.Surface((8, 8), pygame.SRCALPHA)
    pygame.draw.circle(rapid_bullet, (255, 255, 0), (4, 4), 3)
    pygame.draw.circle(rapid_bullet, (255, 255, 150), (4, 4), 1)
    pygame.image.save(rapid_bullet, os.path.join(image_dir, "bullet_rapid.png"))
    
    # Generate button images
    # Normal button
    normal_btn = pygame.Surface((100, 40), pygame.SRCALPHA)
    pygame.draw.rect(normal_btn, (70, 70, 70), (0, 0, 100, 40))
    pygame.draw.rect(normal_btn, (90, 90, 90), (2, 2, 96, 36))
    pygame.image.save(normal_btn, os.path.join(image_dir, "button_normal.png"))
    
    # Hover button
    hover_btn = pygame.Surface((100, 40), pygame.SRCALPHA)
    pygame.draw.rect(hover_btn, (80, 80, 80), (0, 0, 100, 40))
    pygame.draw.rect(hover_btn, (110, 110, 110), (2, 2, 96, 36))
    pygame.image.save(hover_btn, os.path.join(image_dir, "button_hover.png"))
    
    # Pressed button
    pressed_btn = pygame.Surface((100, 40), pygame.SRCALPHA)
    pygame.draw.rect(pressed_btn, (60, 60, 60), (0, 0, 100, 40))
    pygame.draw.rect(pressed_btn, (70, 70, 70), (2, 2, 96, 36))
    pygame.image.save(pressed_btn, os.path.join(image_dir, "button_pressed.png"))
    
    # Generate path tile image
    path_tile = pygame.Surface((40, 40), pygame.SRCALPHA)
    pygame.draw.rect(path_tile, PATH_COLOR, (0, 0, 40, 40))
    pygame.draw.rect(path_tile, (170, 150, 120), (1, 1, 38, 38))
    pygame.image.save(path_tile, os.path.join(image_dir, "path_tile.png"))
    
    # Generate grass tile image
    grass_tile = pygame.Surface((40, 40), pygame.SRCALPHA)
    pygame.draw.rect(grass_tile, GRASS_GREEN, (0, 0, 40, 40))
    # Add some grass details
    pygame.draw.circle(grass_tile, (40, 160, 40), (5, 5), 2)
    pygame.draw.circle(grass_tile, (40, 160, 40), (35, 10), 2)
    pygame.draw.circle(grass_tile, (40, 160, 40), (20, 35), 2)
    pygame.draw.circle(grass_tile, (40, 160, 40), (10, 25), 2)
    pygame.image.save(grass_tile, os.path.join(image_dir, "grass_tile.png"))
    
    print("All assets generated successfully!")
    pygame.quit()

if __name__ == "__main__":
    generate_assets()
