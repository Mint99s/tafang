import pygame

class Button:
    def __init__(self, x, y, width, height, text, action=None, color=None, text_color=(255, 255, 255)):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.action = action
        self.text_color = text_color
        
        # Load button images
        self.normal_image = pygame.image.load("assets/images/button_normal.png").convert_alpha()
        self.hover_image = pygame.image.load("assets/images/button_hover.png").convert_alpha()
        self.pressed_image = pygame.image.load("assets/images/button_pressed.png").convert_alpha()
        
        # Scale images to fit button size
        self.normal_image = pygame.transform.scale(self.normal_image, (width, height))
        self.hover_image = pygame.transform.scale(self.hover_image, (width, height))
        self.pressed_image = pygame.transform.scale(self.pressed_image, (width, height))
        
        # Current state
        self.is_hovered = False
        self.is_pressed = False
        
        # Font
        self.font = pygame.font.Font(None, 24)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            # Check if mouse is over button
            self.is_hovered = self.rect.collidepoint(event.pos)
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left mouse button
                if self.rect.collidepoint(event.pos):
                    self.is_pressed = True
        
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:  # Left mouse button
                if self.is_pressed and self.rect.collidepoint(event.pos):
                    # Button clicked
                    if self.action is not None:
                        self.action()
                self.is_pressed = False
    
    def draw(self, screen):
        # Choose appropriate image
        if self.is_pressed:
            screen.blit(self.pressed_image, self.rect)
        elif self.is_hovered:
            screen.blit(self.hover_image, self.rect)
        else:
            screen.blit(self.normal_image, self.rect)
        
        # Render text
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
    
    def update(self):
        # Check mouse position for hover (in case mouse didn't move but button was clicked elsewhere)
        mouse_pos = pygame.mouse.get_pos()
        self.is_hovered = self.rect.collidepoint(mouse_pos)


class TowerButton(Button):
    def __init__(self, x, y, width, height, tower_type, game_state, text_color=(255, 255, 255)):
        from config.settings import TOWER_TYPES
        self.tower_type = tower_type
        self.stats = TOWER_TYPES[tower_type]
        self.game_state = game_state
        
        # Create text with cost
        text = f"{self.stats['name']} (${self.stats['cost']})"
        super().__init__(x, y, width, height, text, text_color=text_color)
    
    def update(self):
        super().update()
        # Update text to show if affordable
        if self.game_state.gold < self.stats['cost']:
            self.text_color = (150, 150, 150)  # Gray out if not affordable
        else:
            self.text_color = (255, 255, 255)  # White if affordable
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left mouse button
                if self.rect.collidepoint(event.pos):
                    self.is_pressed = True
                    # Set selected tower type in game state
                    if self.game_state.gold >= self.stats['cost']:
                        self.game_state.selected_tower_type = self.tower_type
        
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:  # Left mouse button
                self.is_pressed = False
        
        elif event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
