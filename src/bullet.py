import pygame
import math

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, target, damage, speed=8, bullet_type="basic"):
        super().__init__()
        self.x = x
        self.y = y
        self.target = target
        self.damage = damage
        self.speed = speed
        self.bullet_type = bullet_type
        
        # Load image
        if bullet_type == "basic":
            self.image = pygame.image.load("assets/images/bullet_basic.png").convert_alpha()
        elif bullet_type == "sniper":
            self.image = pygame.image.load("assets/images/bullet_sniper.png").convert_alpha()
        elif bullet_type == "rapid":
            self.image = pygame.image.load("assets/images/bullet_rapid.png").convert_alpha()
        
        self.rect = self.image.get_rect()
        self.rect.center = (int(self.x), int(self.y))
        
        # Calculate initial direction
        self.dx = 0
        self.dy = 0
        self._calculate_direction()
    
    def _calculate_direction(self):
        if self.target is not None and self.target.alive():
            target_x, target_y = self.target.rect.center
            dx = target_x - self.x
            dy = target_y - self.y
            distance = math.sqrt(dx * dx + dy * dy)
            
            if distance > 0:
                self.dx = (dx / distance) * self.speed
                self.dy = (dy / distance) * self.speed
            else:
                self.dx = 0
                self.dy = 0
        else:
            # Target is dead, keep moving in current direction
            pass
    
    def update(self):
        # Update direction if target is still alive
        if self.target is not None and self.target.alive():
            self._calculate_direction()
        
        # Move bullet
        self.x += self.dx
        self.y += self.dy
        self.rect.center = (int(self.x), int(self.y))
        
        # Check if bullet is out of screen
        screen_width, screen_height = pygame.display.get_surface().get_size()
        if (self.x < -50 or self.x > screen_width + 50 or 
            self.y < -50 or self.y > screen_height + 50):
            self.kill()
        
        # Check collision with target
        if self.target is not None and self.target.alive():
            if self.rect.colliderect(self.target.rect):
                # Hit target
                if self.target.take_damage(self.damage):
                    # Target killed, return reward
                    pass
                self.kill()
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
