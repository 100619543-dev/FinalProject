import pyxel
from settings import (
    TILE_SIZE,
    SPRITE_WIDTH,
    SPRITE_HEIGHT,
    SPRITES
)
class Chef:
#Represents a chef being controlled by the player, both chefs use this same class
#Using their player_id will determine which sprite they use
    def __init__(self, player_id, x, y, zone):
        #Identify which player this chef belongs to
        self.player_id = player_id
        #Position of chef on the screen
        self.x = x
        self.y = y
        self.speed = 1
        self.direction = "down"
        #Defines whether the chef belongs to, either the upper or lower kitchen area
        self.zone = zone
        #The chef starts holding nothing
        self.held_item = None
        #Select the correct sprite for each player
        if self.player_id == 1:
            self.sprite_u, self.sprite_v = SPRITES["chef1"]
        elif self.player_id == 2:
            self.sprite_u, self.sprite_v = SPRITES["chef2"]
        else:
            raise ValueError("Your player_id must either 1 or 2")
    def draw(self):
        #This will draw the chef on the screen using its assigned sprite
        pyxel.blt(
            #Position on the screen
            self.x, self.y,
            #Image bank
            0,
            #Coordinates
            self.sprite_u, self.sprite_v,
            #Dimensions
            SPRITE_WIDTH, SPRITE_HEIGHT
        )
