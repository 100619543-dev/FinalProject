import pyxel
from settings import SPRITE_WIDTH, SPRITE_HEIGHT, SPRITES
class Ingredient:
#Represents an ingredient in the kitchen, each of them has a name, a state, and a preparation
    def __init__(self, name, x, y):
        #Ingredient identity.
        self.name = name
        #Position on the screen.
        self.x = x
        self.y = y
        #Ingredients start in their whole state.
        self.state = "whole"
        #Selecting the corresponding sprite.
        self.update_sprite()
    def update_sprite(self):
    #Selects the sprite according to the ingredient's name and current state.
        sprite_key = f"{self.name}_{self.state}"
        #Check that the sprite exists.
        if sprite_key not in SPRITES:
            raise ValueError(f"Sprite not found: {sprite_key}")
        self.sprite_u, self.sprite_v = SPRITES[sprite_key]
    def chop(self):
        #Changes the ingredient from whole to chopped.
        if self.name != "egg":
            self.state = "chopped"
            self.update_sprite()
    def draw(self):
    #Draws the ingredient on the screen.
        pyxel.blt(
            self.x,
            self.y,
            0,
            self.sprite_u,
            self.sprite_v,
            SPRITE_WIDTH,
            SPRITE_HEIGHT
        )
