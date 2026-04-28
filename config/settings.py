# Game Settings
WIDTH = 800
HEIGHT = 600
FPS = 60
TILE_SIZE = 40

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)
DARK_GRAY = (64, 64, 64)
BROWN = (139, 69, 19)
GRASS_GREEN = (34, 139, 34)
PATH_COLOR = (160, 140, 110)

# Path points
PATH_POINTS = [
    (0, 300),
    (200, 300),
    (200, 100),
    (400, 100),
    (400, 400),
    (600, 400),
    (600, 200),
    (800, 200)
]

# Tower spots
TOWER_SPOTS = [
    (120, 220),
    (120, 380),
    (280, 180),
    (280, 320),
    (480, 220),
    (480, 480),
    (680, 320),
    (680, 120)
]

# Game states
MENU = 0
PLAYING = 1
PAUSED = 2
GAME_OVER = 3
VICTORY = 4

# Enemy types
ENEMY_TYPES = {
    "basic": {
        "health": 100,
        "speed": 1.5,
        "reward": 10,
        "color": RED
    },
    "fast": {
        "health": 60,
        "speed": 3.0,
        "reward": 15,
        "color": YELLOW
    },
    "tank": {
        "health": 300,
        "speed": 0.8,
        "reward": 30,
        "color": BROWN
    }
}

# Tower types
TOWER_TYPES = {
    "basic": {
        "name": "Basic Tower",
        "cost": 50,
        "damage": 10,
        "range": 100,
        "fire_rate": 1000,
        "color": BLUE,
        "upgrade_cost": 75,
        "max_level": 3
    },
    "sniper": {
        "name": "Sniper Tower",
        "cost": 100,
        "damage": 25,
        "range": 200,
        "fire_rate": 2000,
        "color": GREEN,
        "upgrade_cost": 150,
        "max_level": 3
    },
    "rapid": {
        "name": "Rapid Tower",
        "cost": 75,
        "damage": 5,
        "range": 80,
        "fire_rate": 300,
        "color": YELLOW,
        "upgrade_cost": 100,
        "max_level": 3
    }
}

# Wave settings
WAVES = [
    {"basic": 5},
    {"basic": 8, "fast": 2},
    {"basic": 6, "fast": 4, "tank": 1},
    {"basic": 5, "fast": 5, "tank": 2},
    {"basic": 8, "fast": 6, "tank": 3},
    {"basic": 10, "fast": 8, "tank": 4},
    {"basic": 12, "fast": 10, "tank": 5}
]

# Base settings
BASE_POSITION = (780, 200)
BASE_HEALTH = 20

# Starting gold
STARTING_GOLD = 150

# Button sizes
BUTTON_WIDTH = 100
BUTTON_HEIGHT = 40
