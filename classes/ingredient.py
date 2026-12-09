import pyxel
from settings import SPRITE_WIDTH, SPRITE_HEIGHT, SPRITES

class Ingredient:

#Represents an ingredient in the kitchen, each of them has a name, a state, and a preparation
    def __init__(self, name, x=0, y=0, state="raw"):
        #Ingredient identity.
        self.name = name
        #Position on the screen.
        self.x = x
        self.y = y
        #Ingredients start in their whole state.
        self.state = state


    def chop(self):
    #Chops the ingredients that require chopping (eggs don't change)
        if self.name != "egg" and self.state == "raw":
            self.state = "chopped"


    def process(self, equipment):
    #Applies the equipment process
        if equipment == "blender":
            self.state = "blended"
        elif equipment == "pan":
            self.state = "cooked"

    def draw(self):
    #Draws the ingredient on the screen.
        key = f"{self.name}_{self.state}"
        if key in SPRITES:
            u, v = SPRITES[key]
            pyxel.blt(
                int(self.x),
                int(self.y),
                0,
                u,
                v,
                SPRITE_WIDTH,
                SPRITE_HEIGHT
            )
