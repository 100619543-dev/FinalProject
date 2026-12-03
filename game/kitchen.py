import pyxel
from settings import (
    TILE_SIZE,
    KITCHEN_COLUMNS,
    KITCHEN_ROWS,
    SPRITE_WIDTH,
    SPRITE_HEIGHT,
    SPRITES
)
class Kitchen:
    #The kitchen layout is stored as a list of lists, each element represents one tile
    def __init__(self):
        #Define the kitchen layout
        #The kitchen has 12 columns and 9 rows
        self.layout = [
            #Row 0: Upper kitchen stations
            [
                "onion_raw", "egg_raw", "chorizo_raw",
                "worktop", "cutting_table", "worktop",
                "blender", "worktop", "worktop",
                "worktop", "worktop", "serve_table"
            ],
            #Row1
            ["floor"] * 12,
            #Row2
            ["floor"] * 12,
            #Row3
            ["floor"] * 12,
            #Row4: Central wall and shared stations
            [
                "wall", "exchange", "wall", "exchange",
                "wall", "bin", "wall", "exchange",
                "wall", "sink", "exchange", "wall"
            ],
            #Row5
            ["floor"] * 12,
            #Row6
            ["floor"] * 12,
            #Row7
            ["floor"] * 12,
            #Row8 Lower kitchen stations
            [
                "tomato_raw", "potato_raw", "worktop",
                "worktop", "worktop", "cutting_table",
                "worktop", "pan", "dish_return",
                "dish_stack", "worktop", "worktop"
            ]
        ]
        #Check that the layout has the correct dimensions.
        assert len(self.layout) == KITCHEN_ROWS
        for row in self.layout:
            assert len(row) == KITCHEN_COLUMNS
    def draw(self):
    #Draws tile
        for row in range(KITCHEN_ROWS):
            for column in range(KITCHEN_COLUMNS):
                #Get the type of tile
                tile = self.layout[row][column]
                #Get the sprite coordinates
                sprite_u, sprite_v = SPRITES[tile]
                #Calculate the screen position
                x = column * TILE_SIZE
                y = 32 + row * TILE_SIZE
                #Draw the tile
                pyxel.blt(
                    x,
                    y,
                    0,
                    sprite_u,
                    sprite_v,
                    SPRITE_WIDTH,
                    SPRITE_HEIGHT
                )
