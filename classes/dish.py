import pyxel
from settings import SPRITE_WIDTH, SPRITE_HEIGHT, SPRITES
class Dish:
#Represents a dish in the kitchen
    def __init__(self, x, y, state="empty_dish"):
        #Position of the dish
        self.x = x
        self.y = y
        #Initial dish state
        self.state = state
        # Select the corresponding sprite
        self.update_sprite()
    def update_sprite(self):
        #Selects the sprite according to the dish state
        sprite_key = self.state
        if sprite_key not in SPRITES:
            raise ValueError(f"Sprite not found: {sprite_key}")
        self.sprite_u, self.sprite_v = SPRITES[sprite_key]
    def set_state(self, new_state):
       #Changes the state of the dish
        self.state = new_state
        self.update_sprite()
    def draw(self):
        #Draws the dish on the screen
        pyxel.blt(
            self.x,
            self.y,
            0,
            self.sprite_u,
            self.sprite_v,
            SPRITE_WIDTH,
            SPRITE_HEIGHT
        )
