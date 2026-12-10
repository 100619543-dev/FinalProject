#Service Rush, Game Settings
#Total dimensions of the games window (in pixels)
SCREEN_WIDTH = 192
SCREEN_HEIGHT = 176
#Each tile in our game measures 16x16 pixels
TILE_SIZE = 16
#The board where they order takes the first 32 pixels
BOARD_HEIGHT = 32
#The kitchens dimensions are 12 columns x 9 rows
KITCHEN_COLUMNS = 12
KITCHEN_ROWS = 9
DISPLAY_SCALE = 3 #To scale the game window
#Initialize the initial values of the game
INITIAL_LEVEL = 1
INITIAL_SCORE = 0
INITIAL_FAILURES = 0
#Establishing the total duration of the game
SERVICE_DURATION = 180
#Maximum number of possible waiting order
MAX_ORDERS = 3
#Number of failure before the game is over
MAX_FAILURES = 3
#Sprite Settings, every sprite is 16x16 pixels
SPRITE_WIDTH = 16
SPRITE_HEIGHT = 16
#Defining where each sprite is
SPRITES = {
    "floor": (0, 0),
    "worktop": (16, 0),
    "chef1": (32, 0),
    "chef2": (48, 0),
    "wall": (64, 0),
    "exchange": (80, 0),
    "bin": (96, 0),
    "dish_return": (112, 0),
    "cutting_table": (128, 0),
    "blender": (144, 0),
    "blender_on": (144, 16),
    "pan": (160, 0),
    "pan_on": (160, 16),
    #Ingredients
    "onion_raw": (176, 0),
    "egg_raw": (192, 0),
    "chorizo_raw": (208, 0),
    "tomato_raw": (224, 0),
    "potato_raw": (240, 0),
    "onion_whole": (176, 16),
    "egg_whole": (192, 16),
    "chorizo_whole": (208, 16),
    "tomato_whole": (224, 16),
    "potato_whole": (240, 16),
    "onion_chopped": (176, 32),
    "chorizo_chopped": (208, 32),
    "tomato_chopped": (224, 32),
    "potato_chopped": (240, 32),
    #Dishes
    "dirty_dish": (0, 32),
    "empty_dish": (16, 32),
    "failed_dish": (0, 48),
    "gazpacho": (16, 48),
    "tortilla": (16, 64),
    "huevos_rotos": (16, 80),
    #Utilities
    "sink": (0, 16),
    "serve_table": (16, 16),
    "dish_stack": (64, 16),
    #Other
    "level_star": (32, 64),
    "empty_star": (32, 80),
    "heart": (48, 64),
    "empty_heart": (48, 80),
    "clock": (64, 80),
    "tick": (80, 80),
    "warning": (80, 64),
    "small_coin": (64, 64),
    "detailed_coin": (64, 48)
}
ASSET_PATH = "assets/sprites.pyxres"

#Sprint 2, movement:
PLAYER_SPEED = 2
PLAYER_SPRINT_SPEED = 3
#Chef movement zones
UPPER_ZONE_MIN_ROW = 1
UPPER_ZONE_MAX_ROW = 3
LOWER_ZONE_MIN_ROW = 5
LOWER_ZONE_MAX_ROW = 7

HUD_HEARTS = 3

#FPS Constant
FPS = 30

#Sprint 4: Recipe settings

#Gazpacho
GAZPACHO_POINTS = 10
GAZPACHO_TIME_LIMIT = 48
GAZPACHO_PENALTY = 5

#Spanish omelette
TORTILLA_POINTS = 12
TORTILLA_TIME_LIMIT = 60
TORTILLA_PENALTY = 6

#Huevos rotos
HUEVOS_ROTOS_POINTS = 12
HUEVOS_ROTOS_TIME_LIMIT = 60
HUEVOS_ROTOS_PENALTY = 6

#Sprint 4: Order generation
INITIAL_ORDERS_PER_LEVEL = 4
ORDERS_PER_LEVEL_INCREMENT = 1
FIRST_ORDER_DELAY = 3
