import pygame
from config.settings import (
    MENU, PLAYING, PAUSED, GAME_OVER, VICTORY,
    STARTING_GOLD, BASE_HEALTH, WAVES
)

class GameState:
    def __init__(self):
        # Game state
        self.current_state = MENU
        
        # Game resources
        self.gold = STARTING_GOLD
        self.base_health = BASE_HEALTH
        
        # Wave system
        self.current_wave = 0
        self.total_waves = len(WAVES)
        self.wave_in_progress = False
        self.wave_start_time = 0
        
        # Tower selection
        self.selected_tower_type = None
        self.selected_tower = None
        
        # Game statistics
        self.score = 0
        self.enemies_killed = 0
    
    def start_game(self):
        """Start a new game"""
        self.current_state = PLAYING
        self.gold = STARTING_GOLD
        self.base_health = BASE_HEALTH
        self.current_wave = 0
        self.wave_in_progress = False
        self.selected_tower_type = None
        self.selected_tower = None
        self.score = 0
        self.enemies_killed = 0
    
    def start_next_wave(self):
        """Start the next wave"""
        if self.current_wave < self.total_waves and not self.wave_in_progress:
            self.current_wave += 1
            self.wave_in_progress = True
            self.wave_start_time = pygame.time.get_ticks()
            return True
        return False
    
    def end_wave(self):
        """End the current wave"""
        self.wave_in_progress = False
        
        # Check for victory
        if self.current_wave >= self.total_waves:
            self.current_state = VICTORY
    
    def take_damage(self, damage=1):
        """Base takes damage"""
        self.base_health -= damage
        
        if self.base_health <= 0:
            self.base_health = 0
            self.current_state = GAME_OVER
    
    def add_gold(self, amount):
        """Add gold to the player"""
        self.gold += amount
        self.score += amount * 10  # Score based on gold earned
    
    def spend_gold(self, amount):
        """Spend gold if available"""
        if self.gold >= amount:
            self.gold -= amount
            return True
        return False
    
    def add_kill(self):
        """Increment kill counter"""
        self.enemies_killed += 1
    
    def toggle_pause(self):
        """Toggle pause state"""
        if self.current_state == PLAYING:
            self.current_state = PAUSED
        elif self.current_state == PAUSED:
            self.current_state = PLAYING
    
    def select_tower_type(self, tower_type):
        """Select a tower type for placement"""
        self.selected_tower_type = tower_type
        self.selected_tower = None  # Deselect any selected tower
    
    def select_tower(self, tower):
        """Select a placed tower for upgrades"""
        self.selected_tower = tower
        self.selected_tower_type = None  # Deselect tower type for placement
    
    def deselect_all(self):
        """Deselect everything"""
        self.selected_tower_type = None
        self.selected_tower = None
    
    def is_menu(self):
        return self.current_state == MENU
    
    def is_playing(self):
        return self.current_state == PLAYING
    
    def is_paused(self):
        return self.current_state == PAUSED
    
    def is_game_over(self):
        return self.current_state == GAME_OVER
    
    def is_victory(self):
        return self.current_state == VICTORY
    
    def get_wave_info(self):
        """Get information about the current wave"""
        if self.current_wave > 0 and self.current_wave <= self.total_waves:
            return WAVES[self.current_wave - 1]
        return None
