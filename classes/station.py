import pyxel
from settings import SPRITE_WIDTH, SPRITE_HEIGHT, SPRITES

class Station:
#Represents a station in the kitchen
    def __init__(self, station_type, x, y):
        self.station_type = station_type
        #Position
        self.x = x
        self.y = y
        #Initial state
        self.state = "off"
        #Items currently placed on this station
        self.item = None
        #Select the corresponding sprite
        self.update_sprite()

    def update_sprite(self):
    #Selects the sprite according to the station type and its state at the time
        #Stations that have different on/off sprites.
        if self.station_type in ["blender", "pan"]:
            if self.state == "on":
                sprite_key = f"{self.station_type}_on"
            else:
                sprite_key = self.station_type
        #Stations with one sprite only
        else:
            sprite_key = self.station_type
        if sprite_key not in SPRITES:
            raise ValueError(f"Sprite not found: {sprite_key}")
        self.sprite_u, self.sprite_v = SPRITES[sprite_key]

    def turn_on(self):
       #Turns on the station
        self.state = "on"
        self.update_sprite()

    def turn_off(self):
        #Turns off the station
        self.state = "off"
        self.update_sprite()

    def draw(self):
        TRANSPARENT_COLOR = 11
        #Draws station on the screen
        pyxel.blt(
            self.x,
            self.y,
            0,
            self.sprite_u,
            self.sprite_v,
            SPRITE_WIDTH,
            SPRITE_HEIGHT,
            TRANSPARENT_COLOR
        )
