import pygame
import sys
from config.settings import (
    WIDTH, HEIGHT, FPS, TOWER_TYPES, MENU, PLAYING, PAUSED, GAME_OVER, VICTORY,
    BUTTON_WIDTH, BUTTON_HEIGHT
)
from src.game_state import GameState
from src.map import Map
from src.wave_manager import WaveManager
from src.tower import Tower
from src.button import Button, TowerButton

class TowerDefenseGame:
    def __init__(self):
        pygame.init()
        
        # Set up the screen
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Tower Defense Game")
        
        # Clock for controlling FPS
        self.clock = pygame.time.Clock()
        
        # Game components
        self.game_state = GameState()
        self.map = Map()
        self.wave_manager = WaveManager(self.game_state)
        
        # Game objects
        self.towers = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        
        # UI Components
        self.buttons = []
        self.tower_buttons = []
        self._setup_buttons()
        
        # Fonts
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
    
    def _setup_buttons(self):
        """Set up game buttons"""
        # Main menu buttons
        self.start_button = Button(
            WIDTH // 2 - BUTTON_WIDTH // 2,
            HEIGHT // 2 - 60,
            BUTTON_WIDTH, BUTTON_HEIGHT,
            "Start Game",
            action=self._start_game
        )
        self.quit_button = Button(
            WIDTH // 2 - BUTTON_WIDTH // 2,
            HEIGHT // 2 + 20,
            BUTTON_WIDTH, BUTTON_HEIGHT,
            "Quit",
            action=self._quit_game
        )
        
        # In-game buttons
        self.pause_button = Button(
            WIDTH - BUTTON_WIDTH - 20, 10,
            BUTTON_WIDTH, BUTTON_HEIGHT,
            "Pause",
            action=self.game_state.toggle_pause
        )
        
        self.start_wave_button = Button(
            WIDTH - BUTTON_WIDTH - 20, 60,
            BUTTON_WIDTH, BUTTON_HEIGHT,
            "Start Wave",
            action=self._start_wave
        )
        
        # Tower selection buttons
        tower_types = list(TOWER_TYPES.keys())
        for i, tower_type in enumerate(tower_types):
            button = TowerButton(
                20, 10 + i * 55,
                150, 50,
                tower_type,
                self.game_state
            )
            self.tower_buttons.append(button)
        
        # Upgrade and sell buttons (will be shown when tower is selected)
        self.upgrade_button = Button(
            WIDTH - BUTTON_WIDTH - 20, 110,
            BUTTON_WIDTH, BUTTON_HEIGHT,
            "Upgrade",
            action=self._upgrade_tower
        )
        
        self.sell_button = Button(
            WIDTH - BUTTON_WIDTH - 20, 160,
            BUTTON_WIDTH, BUTTON_HEIGHT,
            "Sell",
            action=self._sell_tower
        )
        
        # Game over buttons
        self.game_over_restart_button = Button(
            WIDTH // 2 - BUTTON_WIDTH // 2,
            HEIGHT // 2,
            BUTTON_WIDTH, BUTTON_HEIGHT,
            "Restart",
            action=self._start_game
        )
        
        self.game_over_quit_button = Button(
            WIDTH // 2 - BUTTON_WIDTH // 2,
            HEIGHT // 2 + 60,
            BUTTON_WIDTH, BUTTON_HEIGHT,
            "Quit",
            action=self._quit_game
        )
    
    def _start_game(self):
        """Start a new game"""
        self.game_state.start_game()
        self.wave_manager.reset()
        self.towers.empty()
        self.bullets.empty()
        self.map = Map()  # Reset map to free all spots
    
    def _quit_game(self):
        """Quit the game"""
        pygame.quit()
        sys.exit()
    
    def _start_wave(self):
        """Start the next wave"""
        if self.game_state.start_next_wave():
            self.wave_manager.start_wave(self.game_state.current_wave)
    
    def _upgrade_tower(self):
        """Upgrade the selected tower"""
        if self.game_state.selected_tower is not None:
            tower = self.game_state.selected_tower
            upgrade_cost = tower.upgrade_cost
            
            if self.game_state.spend_gold(upgrade_cost):
                tower.upgrade()
    
    def _sell_tower(self):
        """Sell the selected tower"""
        if self.game_state.selected_tower is not None:
            tower = self.game_state.selected_tower
            # Sell for 50% of cost
            sell_value = int(tower.cost * 0.5 * tower.level)
            self.game_state.add_gold(sell_value)
            
            # Free the spot
            self.map.free_spot(tower.position)
            
            # Remove the tower
            tower.kill()
            self.game_state.deselect_all()
    
    def _handle_events(self):
        """Handle game events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._quit_game()
            
            # Handle menu events
            if self.game_state.is_menu():
                self.start_button.handle_event(event)
                self.quit_button.handle_event(event)
            
            # Handle game over events
            elif self.game_state.is_game_over() or self.game_state.is_victory():
                self.game_over_restart_button.handle_event(event)
                self.game_over_quit_button.handle_event(event)
            
            # Handle in-game events
            elif self.game_state.is_playing() or self.game_state.is_paused():
                # Pause button
                self.pause_button.handle_event(event)
                
                # Start wave button
                self.start_wave_button.handle_event(event)
                
                # Tower selection buttons
                for button in self.tower_buttons:
                    button.handle_event(event)
                
                # Upgrade and sell buttons (only if tower is selected)
                if self.game_state.selected_tower is not None:
                    self.upgrade_button.handle_event(event)
                    self.sell_button.handle_event(event)
                
                # Tower placement
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Left click
                        mouse_x, mouse_y = event.pos
                        
                        # Check if clicking on any button - if so, skip tower logic
                        clicked_on_button = False
                        
                        # Check pause button
                        if self.pause_button.rect.collidepoint(mouse_x, mouse_y):
                            clicked_on_button = True
                        
                        # Check start wave button
                        if self.start_wave_button.rect.collidepoint(mouse_x, mouse_y):
                            clicked_on_button = True
                        
                        # Check tower selection buttons
                        for button in self.tower_buttons:
                            if button.rect.collidepoint(mouse_x, mouse_y):
                                clicked_on_button = True
                                break
                        
                        # Check upgrade and sell buttons (if tower is selected)
                        if self.game_state.selected_tower is not None:
                            if self.upgrade_button.rect.collidepoint(mouse_x, mouse_y):
                                clicked_on_button = True
                            if self.sell_button.rect.collidepoint(mouse_x, mouse_y):
                                clicked_on_button = True
                        
                        # Only proceed with tower logic if not clicking on a button
                        if not clicked_on_button:
                            # Check if clicking on a tower spot
                            spot = self.map.get_spot_at_position(mouse_x, mouse_y)
                            
                            if spot is not None and self.game_state.selected_tower_type is not None:
                                # Try to place a tower
                                if self.map.is_spot_available(spot):
                                    tower_type = self.game_state.selected_tower_type
                                    tower_stats = TOWER_TYPES[tower_type]
                                    
                                    if self.game_state.gold >= tower_stats["cost"]:
                                        # Create tower
                                        tower = Tower(tower_type, spot)
                                        self.towers.add(tower)
                                        
                                        # Deduct gold
                                        self.game_state.spend_gold(tower_stats["cost"])
                                        
                                        # Occupy spot
                                        self.map.occupy_spot(spot)
                                        
                                        # Deselect tower type
                                        self.game_state.deselect_all()
                            else:
                                # Check if clicking on an existing tower
                                clicked_tower = None
                                for tower in self.towers:
                                    if tower.rect.collidepoint(mouse_x, mouse_y):
                                        clicked_tower = tower
                                        break
                                
                                if clicked_tower is not None:
                                    # Select this tower
                                    self.game_state.select_tower(clicked_tower)
                                else:
                                    # Clicked on empty space, deselect
                                    self.game_state.deselect_all()
                
                # Right click to deselect
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 3:  # Right click
                        self.game_state.deselect_all()
    
    def _update(self):
        """Update game state"""
        if self.game_state.is_playing():
            # Update wave manager
            self.wave_manager.update()
            
            # Update towers
            enemies = self.wave_manager.get_all_enemies()
            for tower in self.towers:
                tower.update(enemies, self.bullets)
            
            # Update bullets
            self.bullets.update()
            
            # Check for bullet collisions with enemies
            for bullet in self.bullets:
                for enemy in self.wave_manager.enemies:
                    if bullet.rect.colliderect(enemy.rect):
                        if enemy.take_damage(bullet.damage):
                            # Enemy killed
                            self.game_state.add_gold(enemy.reward)
                            self.game_state.add_kill()
                            enemy.kill()
                        bullet.kill()
                        break
            
            # Update tower buttons
            for button in self.tower_buttons:
                button.update()
        
        # Show range for selected tower
        for tower in self.towers:
            if tower == self.game_state.selected_tower:
                tower.show_range = True
            else:
                tower.show_range = False
    
    def _draw(self):
        """Draw everything on the screen"""
        # Fill background
        self.screen.fill((0, 0, 0))
        
        if self.game_state.is_menu():
            self._draw_menu()
        elif self.game_state.is_game_over():
            self._draw_game_over()
        elif self.game_state.is_victory():
            self._draw_victory()
        else:
            self._draw_game()
        
        # Update the display
        pygame.display.flip()
    
    def _draw_menu(self):
        """Draw the main menu"""
        # Background
        self.screen.fill((30, 30, 30))
        
        # Title
        title_text = self.font_large.render("Tower Defense", True, (255, 255, 255))
        title_rect = title_text.get_rect(center=(WIDTH // 2, HEIGHT // 4))
        self.screen.blit(title_text, title_rect)
        
        # Instructions
        instructions = [
            "Click tower spots to place towers",
            "Earn gold by killing enemies",
            "Upgrade towers to make them stronger",
            "Don't let enemies reach the base!"
        ]
        
        for i, instruction in enumerate(instructions):
            text = self.font_small.render(instruction, True, (200, 200, 200))
            text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 120 + i * 30))
            self.screen.blit(text, text_rect)
        
        # Buttons
        self.start_button.draw(self.screen)
        self.quit_button.draw(self.screen)
    
    def _draw_game_over(self):
        """Draw game over screen"""
        # Semi-transparent overlay
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (0, 0, 0, 200), (0, 0, WIDTH, HEIGHT))
        self.screen.blit(overlay, (0, 0))
        
        # Game over text
        game_over_text = self.font_large.render("Game Over!", True, (255, 0, 0))
        game_over_rect = game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 3))
        self.screen.blit(game_over_text, game_over_rect)
        
        # Stats
        wave_text = self.font_medium.render(f"Waves Survived: {self.game_state.current_wave - 1}", True, (255, 255, 255))
        wave_rect = wave_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40))
        self.screen.blit(wave_text, wave_rect)
        
        kill_text = self.font_medium.render(f"Enemies Killed: {self.game_state.enemies_killed}", True, (255, 255, 255))
        kill_rect = kill_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 10))
        self.screen.blit(kill_text, kill_rect)
        
        # Buttons
        self.game_over_restart_button.draw(self.screen)
        self.game_over_quit_button.draw(self.screen)
    
    def _draw_victory(self):
        """Draw victory screen"""
        # Semi-transparent overlay
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (0, 0, 0, 200), (0, 0, WIDTH, HEIGHT))
        self.screen.blit(overlay, (0, 0))
        
        # Victory text
        victory_text = self.font_large.render("Victory!", True, (0, 255, 0))
        victory_rect = victory_text.get_rect(center=(WIDTH // 2, HEIGHT // 3))
        self.screen.blit(victory_text, victory_rect)
        
        # Stats
        health_text = self.font_medium.render(f"Base Health Remaining: {self.game_state.base_health}", True, (255, 255, 255))
        health_rect = health_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40))
        self.screen.blit(health_text, health_rect)
        
        gold_text = self.font_medium.render(f"Final Gold: {self.game_state.gold}", True, (255, 255, 255))
        gold_rect = gold_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 10))
        self.screen.blit(gold_text, gold_rect)
        
        kill_text = self.font_medium.render(f"Total Kills: {self.game_state.enemies_killed}", True, (255, 255, 255))
        kill_rect = kill_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20))
        self.screen.blit(kill_text, kill_rect)
        
        # Buttons
        self.game_over_restart_button.draw(self.screen)
        self.game_over_quit_button.draw(self.screen)
    
    def _draw_game(self):
        """Draw the game"""
        # Draw map
        self.map.draw(self.screen, self.game_state)
        
        # Draw towers
        for tower in self.towers:
            tower.draw(self.screen)
        
        # Draw enemies
        self.wave_manager.draw(self.screen)
        
        # Draw bullets
        for bullet in self.bullets:
            bullet.draw(self.screen)
        
        # Draw UI
        self._draw_ui()
    
    def _draw_ui(self):
        """Draw the UI elements"""
        # Top bar background
        top_bar = pygame.Surface((WIDTH, 90))
        top_bar.fill((40, 40, 40))
        top_bar.set_alpha(200)
        self.screen.blit(top_bar, (0, 0))
        
        # Gold display
        gold_text = self.font_medium.render(f"Gold: {self.game_state.gold}", True, (255, 215, 0))
        self.screen.blit(gold_text, (200, 10))
        
        # Wave display
        wave_text = self.font_medium.render(
            f"Wave: {self.game_state.current_wave}/{self.game_state.total_waves}", 
            True, (255, 255, 255)
        )
        self.screen.blit(wave_text, (200, 45))
        
        # Base health display
        health_text = self.font_medium.render(
            f"Base Health: {self.game_state.base_health}", 
            True, (0, 255, 0) if self.game_state.base_health > 10 else 
            (255, 0, 0) if self.game_state.base_health <= 5 else (255, 255, 0)
        )
        self.screen.blit(health_text, (400, 10))
        
        # Pause indicator
        if self.game_state.is_paused():
            pause_text = self.font_large.render("PAUSED", True, (255, 255, 0))
            pause_rect = pause_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            self.screen.blit(pause_text, pause_rect)
        
        # Tower selection buttons
        for button in self.tower_buttons:
            button.draw(self.screen)
        
        # Pause and start wave buttons
        self.pause_button.draw(self.screen)
        if not self.game_state.wave_in_progress and self.game_state.current_wave < self.game_state.total_waves:
            self.start_wave_button.draw(self.screen)
        
        # Upgrade and sell buttons (if tower is selected)
        if self.game_state.selected_tower is not None:
            tower = self.game_state.selected_tower
            
            # Show tower info
            info_texts = [
                f"{TOWER_TYPES[tower.tower_type]['name']} Lv.{tower.level}",
                f"Damage: {tower.damage}",
                f"Range: {tower.range}",
                f"Fire Rate: {1000 // tower.fire_rate}/s"
            ]
            
            if tower.level < tower.max_level:
                info_texts.append(f"Upgrade Cost: ${tower.upgrade_cost}")
            
            for i, text in enumerate(info_texts):
                info = self.font_small.render(text, True, (255, 255, 255))
                self.screen.blit(info, (WIDTH - 200, 250 + i * 25))
            
            # Draw buttons
            if tower.level < tower.max_level:
                # Only show upgrade button if not max level
                if self.game_state.gold >= tower.upgrade_cost:
                    self.upgrade_button.draw(self.screen)
                else:
                    # Gray out upgrade button if can't afford
                    gray_button = self.upgrade_button.normal_image.copy()
                    gray_surface = pygame.Surface(gray_button.get_size(), pygame.SRCALPHA)
                    gray_surface.fill((100, 100, 100, 150))
                    gray_button.blit(gray_surface, (0, 0))
                    self.screen.blit(gray_button, self.upgrade_button.rect)
                    
                    # Draw text
                    text_surface = self.upgrade_button.font.render(
                        self.upgrade_button.text, True, (150, 150, 150)
                    )
                    text_rect = text_surface.get_rect(center=self.upgrade_button.rect.center)
                    self.screen.blit(text_surface, text_rect)
            
            self.sell_button.draw(self.screen)
        
        # Selected tower type indicator
        if self.game_state.selected_tower_type is not None:
            tower_type = self.game_state.selected_tower_type
            tower_info = TOWER_TYPES[tower_type]
            
            # Show what will be placed
            indicator_text = self.font_small.render(
                f"Placing: {tower_info['name']} (${tower_info['cost']})",
                True, (0, 255, 0)
            )
            self.screen.blit(indicator_text, (WIDTH // 2 - 100, HEIGHT - 30))
            
            # Show right click to cancel
            cancel_text = self.font_small.render("Right-click to cancel", True, (200, 200, 200))
            self.screen.blit(cancel_text, (WIDTH // 2 - 70, HEIGHT - 10))
    
    def run(self):
        """Main game loop"""
        while True:
            self._handle_events()
            self._update()
            self._draw()
            self.clock.tick(FPS)
