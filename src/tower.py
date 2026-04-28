import pygame
import math
import time
from config.settings import TOWER_TYPES
from src.bullet import Bullet

class Tower(pygame.sprite.Sprite):
    def __init__(self, tower_type, position):
        super().__init__()
        self.tower_type = tower_type
        self.stats = TOWER_TYPES[tower_type].copy()
        self.cost = self.stats["cost"]
        self.damage = self.stats["damage"]
        self.range = self.stats["range"]
        self.fire_rate = self.stats["fire_rate"]
        self.color = self.stats["color"]
        self.upgrade_cost = self.stats["upgrade_cost"]
        self.max_level = self.stats["max_level"]
        
        self.level = 1
        self.position = position
        self.x, self.y = position
        
        # Load image
        if tower_type == "basic":
            self.image = pygame.image.load("assets/images/tower_basic.png").convert_alpha()
        elif tower_type == "sniper":
            self.image = pygame.image.load("assets/images/tower_sniper.png").convert_alpha()
        elif tower_type == "rapid":
            self.image = pygame.image.load("assets/images/tower_rapid.png").convert_alpha()
        
        self.rect = self.image.get_rect()
        self.rect.center = (int(self.x), int(self.y))
        
        # Shooting
        self.last_shot = 0
        self.target = None
        self.show_range = False
        
        # Upgrade multiplier
        self.upgrade_multiplier = 1.5
    
    def upgrade(self):
        if self.level < self.max_level:
            self.level += 1
            self.damage = int(self.damage * self.upgrade_multiplier)
            self.range = int(self.range * 1.2)
            self.fire_rate = int(self.fire_rate * 0.8)
            self.upgrade_cost = int(self.upgrade_cost * self.upgrade_multiplier)
            return True
        return False
    
    def find_target(self, enemies):
        closest_enemy = None
        closest_distance = float('inf')
        
        for enemy in enemies:
            dx = enemy.x - self.x
            dy = enemy.y - self.y
            distance = math.sqrt(dx * dx + dy * dy)
            
            # Check if enemy is in range
            if distance <= self.range:
                # Find the enemy that is farthest along the path (closest to base)
                if closest_enemy is None or enemy.path_index > closest_enemy.path_index:
                    closest_enemy = enemy
        
        return closest_enemy
    
    def shoot(self, enemies, bullet_group):
        current_time = pygame.time.get_ticks()
        
        # Find target if none
        if self.target is None or not self.target.alive():
            self.target = self.find_target(enemies)
        
        # Shoot if target is in range and cooldown is done
        if self.target is not None and self.target.alive():
            # Check if target is still in range
            dx = self.target.x - self.x
            dy = self.target.y - self.y
            distance = math.sqrt(dx * dx + dy * dy)
            
            if distance <= self.range:
                if current_time - self.last_shot >= self.fire_rate:
                    # Create bullet
                    bullet = Bullet(
                        self.x, self.y,
                        self.target,
                        self.damage,
                        bullet_type=self.tower_type
                    )
                    bullet_group.add(bullet)
                    self.last_shot = current_time
            else:
                # Target out of range, find new target
                self.target = None
    
    def draw_range_circle(self, screen):
        if self.show_range:
            # Draw semi-transparent range circle
            surface = pygame.Surface((self.range * 2, self.range * 2), pygame.SRCALPHA)
            pygame.draw.circle(surface, (100, 100, 255, 50), (self.range, self.range), self.range)
            pygame.draw.circle(surface, (100, 100, 255, 150), (self.range, self.range), self.range, 2)
            screen.blit(surface, (self.x - self.range, self.y - self.range))
    
    def draw(self, screen):
        self.draw_range_circle(screen)
        screen.blit(self.image, self.rect)
        
        # Draw level indicator
        if self.level > 1:
            font = pygame.font.Font(None, 20)
            text = font.render(f"Lv{self.level}", True, (255, 255, 255))
            text_rect = text.get_rect(center=(self.x, self.y + 25))
            screen.blit(text, text_rect)
    
    def update(self, enemies, bullet_group):
        self.shoot(enemies, bullet_group)
