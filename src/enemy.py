import pygame
import math
from config.settings import ENEMY_TYPES, PATH_POINTS, BASE_POSITION

class Enemy(pygame.sprite.Sprite):
    def __init__(self, enemy_type, path_points=PATH_POINTS):
        super().__init__()
        self.enemy_type = enemy_type
        self.stats = ENEMY_TYPES[enemy_type].copy()
        self.health = self.stats["health"]
        self.max_health = self.stats["health"]
        self.speed = self.stats["speed"]
        self.reward = self.stats["reward"]
        
        # Load image
        if enemy_type == "basic":
            self.image = pygame.image.load("assets/images/enemy_basic.png").convert_alpha()
        elif enemy_type == "fast":
            self.image = pygame.image.load("assets/images/enemy_fast.png").convert_alpha()
        elif enemy_type == "tank":
            self.image = pygame.image.load("assets/images/enemy_tank.png").convert_alpha()
        
        self.rect = self.image.get_rect()
        
        # Path following
        self.path_points = path_points
        self.path_index = 0
        self.x, self.y = self.path_points[0]
        self.rect.center = (int(self.x), int(self.y))
        
        # Movement
        self.dx = 0
        self.dy = 0
        self.at_end = False
        
        # Calculate initial direction
        if len(self.path_points) > 1:
            self._calculate_direction()
    
    def _calculate_direction(self):
        if self.path_index < len(self.path_points) - 1:
            target_x, target_y = self.path_points[self.path_index + 1]
            dx = target_x - self.x
            dy = target_y - self.y
            distance = math.sqrt(dx * dx + dy * dy)
            
            if distance > 0:
                self.dx = (dx / distance) * self.speed
                self.dy = (dy / distance) * self.speed
            else:
                self.dx = 0
                self.dy = 0
    
    def update(self):
        if self.at_end:
            return
        
        # Move enemy
        self.x += self.dx
        self.y += self.dy
        self.rect.center = (int(self.x), int(self.y))
        
        # Check if reached next path point
        if self.path_index < len(self.path_points) - 1:
            target_x, target_y = self.path_points[self.path_index + 1]
            dx = target_x - self.x
            dy = target_y - self.y
            distance = math.sqrt(dx * dx + dy * dy)
            
            # If close enough to target, move to next point
            if distance < self.speed * 2:
                self.path_index += 1
                self.x, self.y = self.path_points[self.path_index]
                self.rect.center = (int(self.x), int(self.y))
                
                # Check if reached end
                if self.path_index >= len(self.path_points) - 1:
                    self.at_end = True
                else:
                    self._calculate_direction()
    
    def take_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            return True  # Enemy killed
        return False
    
    def draw_health_bar(self, screen):
        # Calculate health bar position (above enemy)
        bar_width = self.rect.width
        bar_height = 5
        bar_x = self.rect.x
        bar_y = self.rect.y - 10
        
        # Background bar
        pygame.draw.rect(screen, (100, 100, 100), (bar_x, bar_y, bar_width, bar_height))
        
        # Health bar
        health_ratio = self.health / self.max_health
        health_width = int(bar_width * health_ratio)
        
        if health_ratio > 0.5:
            color = (0, 255, 0)  # Green
        elif health_ratio > 0.25:
            color = (255, 255, 0)  # Yellow
        else:
            color = (255, 0, 0)  # Red
        
        pygame.draw.rect(screen, color, (bar_x, bar_y, health_width, bar_height))
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
        self.draw_health_bar(screen)
