import pygame
import random
from config.settings import WAVES
from src.enemy import Enemy

class WaveManager:
    def __init__(self, game_state):
        self.game_state = game_state
        self.enemies = pygame.sprite.Group()
        self.spawn_delay = 1000  # 1 second between spawns
        self.last_spawn = 0
        self.current_wave_enemies = {}
        self.total_enemies_to_spawn = 0
        self.enemies_spawned = 0
    
    def start_wave(self, wave_number):
        """Start spawning enemies for the given wave"""
        if wave_number < 1 or wave_number > len(WAVES):
            return
        
        # Get wave configuration
        wave_config = WAVES[wave_number - 1]
        
        # Copy the wave config to track spawn progress
        self.current_wave_enemies = wave_config.copy()
        
        # Calculate total enemies
        self.total_enemies_to_spawn = sum(wave_config.values())
        self.enemies_spawned = 0
        
        # Reset spawn timer
        self.last_spawn = pygame.time.get_ticks() - self.spawn_delay  # Spawn first enemy immediately
    
    def update(self):
        """Update wave manager - spawn enemies and update existing ones"""
        current_time = pygame.time.get_ticks()
        
        # Spawn enemies if there are still enemies to spawn
        if self.game_state.wave_in_progress and self.enemies_spawned < self.total_enemies_to_spawn:
            if current_time - self.last_spawn >= self.spawn_delay:
                self._spawn_enemy()
                self.last_spawn = current_time
        
        # Update existing enemies
        for enemy in self.enemies:
            enemy.update()
            
            # Check if enemy reached the end
            if enemy.at_end:
                self.game_state.take_damage()
                enemy.kill()
            
            # Check if enemy is dead
            if not enemy.alive():
                continue
        
        # Check if wave is complete
        if (self.game_state.wave_in_progress and 
            self.enemies_spawned >= self.total_enemies_to_spawn and 
            len(self.enemies) == 0):
            self.game_state.end_wave()
    
    def _spawn_enemy(self):
        """Spawn a random enemy from the current wave"""
        if not self.current_wave_enemies:
            return
        
        # Choose a random enemy type that still has enemies to spawn
        available_types = [enemy_type for enemy_type, count in self.current_wave_enemies.items() if count > 0]
        
        if not available_types:
            return
        
        enemy_type = random.choice(available_types)
        
        # Create enemy
        enemy = Enemy(enemy_type)
        self.enemies.add(enemy)
        
        # Decrement count
        self.current_wave_enemies[enemy_type] -= 1
        self.enemies_spawned += 1
        
        # Remove from dict if count reaches 0
        if self.current_wave_enemies[enemy_type] <= 0:
            del self.current_wave_enemies[enemy_type]
    
    def get_all_enemies(self):
        """Return all active enemies as a list"""
        return list(self.enemies)
    
    def draw(self, screen):
        """Draw all enemies"""
        for enemy in self.enemies:
            enemy.draw(screen)
    
    def reset(self):
        """Reset wave manager"""
        self.enemies.empty()
        self.current_wave_enemies = {}
        self.total_enemies_to_spawn = 0
        self.enemies_spawned = 0
