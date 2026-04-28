import pygame
from config.settings import (
    WIDTH, HEIGHT, TILE_SIZE, GRASS_GREEN, 
    PATH_COLOR, PATH_POINTS, TOWER_SPOTS, BASE_POSITION
)

class Map:
    def __init__(self):
        self.width = WIDTH
        self.height = HEIGHT
        self.tile_size = TILE_SIZE
        
        # Load tile images
        self.grass_tile = pygame.image.load("assets/images/grass_tile.png").convert_alpha()
        self.path_tile = pygame.image.load("assets/images/path_tile.png").convert_alpha()
        self.tower_spot = pygame.image.load("assets/images/tower_spot.png").convert_alpha()
        self.base_image = pygame.image.load("assets/images/base.png").convert_alpha()
        
        # Create map grid
        self.grid = []
        self._create_grid()
        
        # Tower spots
        self.tower_spots = TOWER_SPOTS
        self.available_spots = TOWER_SPOTS.copy()  # Spots where towers can be placed
    
    def _create_grid(self):
        # Create a grid of tiles
        cols = self.width // self.tile_size + 1
        rows = self.height // self.tile_size + 1
        
        self.grid = []
        for row in range(rows):
            self.grid.append(["grass"] * cols)
        
        # Mark path tiles
        self._mark_path_tiles()
    
    def _mark_path_tiles(self):
        # Draw the path on the grid by checking each tile
        for i in range(len(PATH_POINTS) - 1):
            start = PATH_POINTS[i]
            end = PATH_POINTS[i + 1]
            
            # Determine the direction of the line
            dx = end[0] - start[0]
            dy = end[1] - start[1]
            
            # Calculate the number of steps based on the longer distance
            steps = max(abs(dx), abs(dy))
            
            for step in range(steps + 1):
                # Interpolate position
                x = start[0] + (dx * step / steps) if steps > 0 else start[0]
                y = start[1] + (dy * step / steps) if steps > 0 else start[1]
                
                # Convert to grid coordinates
                col = int(x // self.tile_size)
                row = int(y // self.tile_size)
                
                # Mark the tile and surrounding tiles to ensure path is wide enough
                for r in range(max(0, row - 1), min(len(self.grid), row + 2)):
                    for c in range(max(0, col - 1), min(len(self.grid[0]), col + 2)):
                        # Check if this tile is close enough to the line
                        tile_center_x = c * self.tile_size + self.tile_size // 2
                        tile_center_y = r * self.tile_size + self.tile_size // 2
                        
                        # Check distance from line segment
                        if self._is_point_near_line(
                            tile_center_x, tile_center_y,
                            start[0], start[1], end[0], end[1],
                            self.tile_size
                        ):
                            self.grid[r][c] = "path"
    
    def _is_point_near_line(self, px, py, x1, y1, x2, y2, threshold):
        """Check if a point is within threshold distance of a line segment"""
        # Vector AB
        ab_x = x2 - x1
        ab_y = y2 - y1
        
        # Vector AP
        ap_x = px - x1
        ap_y = py - y1
        
        # Calculate squared length of AB
        ab_squared = ab_x * ab_x + ab_y * ab_y
        
        if ab_squared == 0:
            # Start and end are the same point
            distance_squared = ap_x * ap_x + ap_y * ap_y
            return distance_squared <= threshold * threshold
        
        # Calculate projection of AP onto AB
        t = (ap_x * ab_x + ap_y * ab_y) / ab_squared
        
        # Clamp t to [0, 1]
        t = max(0, min(1, t))
        
        # Closest point on line segment
        closest_x = x1 + t * ab_x
        closest_y = y1 + t * ab_y
        
        # Distance squared from point to closest point
        distance_squared = (px - closest_x) ** 2 + (py - closest_y) ** 2
        
        return distance_squared <= threshold * threshold
    
    def get_spot_at_position(self, x, y):
        """Find a tower spot near the given position"""
        for spot in self.tower_spots:
            dx = x - spot[0]
            dy = y - spot[1]
            distance = (dx * dx + dy * dy) ** 0.5
            if distance < 30:  # 30 pixel radius
                return spot
        return None
    
    def is_spot_available(self, spot):
        """Check if a spot is available for tower placement"""
        return spot in self.available_spots
    
    def occupy_spot(self, spot):
        """Mark a spot as occupied"""
        if spot in self.available_spots:
            self.available_spots.remove(spot)
    
    def free_spot(self, spot):
        """Mark a spot as available"""
        if spot not in self.available_spots:
            self.available_spots.append(spot)
    
    def draw(self, screen, game_state=None):
        # Draw the grid
        for row in range(len(self.grid)):
            for col in range(len(self.grid[row])):
                x = col * self.tile_size
                y = row * self.tile_size
                
                if self.grid[row][col] == "path":
                    screen.blit(self.path_tile, (x, y))
                else:
                    screen.blit(self.grass_tile, (x, y))
        
        # Draw tower spots
        for spot in self.tower_spots:
            # Check if spot is available
            is_available = self.is_spot_available(spot)
            
            if is_available:
                # Draw available spot
                screen.blit(self.tower_spot, (spot[0] - 30, spot[1] - 30))
                
                # Highlight if player is placing a tower
                if game_state is not None and game_state.selected_tower_type is not None:
                    # Draw semi-transparent highlight
                    highlight = pygame.Surface((60, 60), pygame.SRCALPHA)
                    pygame.draw.circle(highlight, (0, 255, 0, 80), (30, 30), 30)
                    screen.blit(highlight, (spot[0] - 30, spot[1] - 30))
        
        # Draw base
        base_rect = self.base_image.get_rect(center=BASE_POSITION)
        screen.blit(self.base_image, base_rect)
