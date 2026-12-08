import pyxel
from settings import (
    TILE_SIZE,
    KITCHEN_COLUMNS,
    KITCHEN_ROWS,
    SPRITE_WIDTH,
    SPRITE_HEIGHT,
    SPRITES,
    UPPER_ZONE_MIN_ROW,
    UPPER_ZONE_MAX_ROW,
    LOWER_ZONE_MIN_ROW,
    LOWER_ZONE_MAX_ROW,
    BOARD_HEIGHT,
)
class Kitchen:
#Stores the kitchen layout and how the chefs can move through it
    def __init__(self):
        #Using Figure 1 of the PDF:
        self.layout = [
            #ROW0: Upper stations
            [
                "onion_raw", "egg_raw", "chorizo_raw",
                "worktop", "cutting_table", "worktop",
                "blender", "worktop", "worktop",
                "worktop", "worktop", "serve_table"
            ],
            #ROW1
            ["floor"] * 12,
            #ROW2
            ["floor"] * 12,
            #ROW3
            ["floor"] * 12,
            #ROW4: wall and shared stations
            [
                "wall", "exchange", "wall", "exchange",
                "wall", "bin", "wall", "exchange",
                "wall", "sink", "exchange", "wall"
            ],
            #ROW5
            ["floor"] * 12,
            #ROW6
            ["floor"] * 12,
            #ROW7
            ["floor"] * 12,
            #ROW 8:Lower stations
            [
                "tomato_raw", "potato_raw", "worktop",
                "worktop", "worktop", "cutting_table",
                "worktop", "pan", "dish_return",
                "dish_stack", "worktop", "worktop"
            ]
        ]
        #Verify the dimensions of the layout
        assert len(self.layout) == KITCHEN_ROWS
        for row in self.layout:
            assert len(row) == KITCHEN_COLUMNS
    def can_move(self, x, y, zone):
        #Check horizontal screen boundaries
        if x < 0 or x + SPRITE_WIDTH > KITCHEN_COLUMNS * TILE_SIZE:
            return False
        #Check vertical screen boundaries
        if y < BOARD_HEIGHT or y + SPRITE_HEIGHT > BOARD_HEIGHT + KITCHEN_ROWS * TILE_SIZE:
            return False
        #Select the allowed rows
        if zone == "upper":
            min_row = UPPER_ZONE_MIN_ROW
            max_row = UPPER_ZONE_MAX_ROW
        elif zone == "lower":
            min_row = LOWER_ZONE_MIN_ROW
            max_row = LOWER_ZONE_MAX_ROW
        else:
            raise ValueError("Zone must be 'upper' or 'lower'")

        left_column = int(x // TILE_SIZE)
        right_column = int((x + SPRITE_WIDTH - 1) // TILE_SIZE)

        top_row = int((y - BOARD_HEIGHT) // TILE_SIZE)
        bottom_row = int((y + SPRITE_HEIGHT - 1 - BOARD_HEIGHT) // TILE_SIZE)
        #Check  boundaries
        if top_row < min_row or bottom_row > max_row:
            return False

        # Check every tile occupied by the chef.
        for row in range(top_row, bottom_row + 1):
            for column in range(left_column, right_column + 1):

                if self.layout[row][column] != "floor":
                    return False

        return True

    def draw(self):
        for row in range(KITCHEN_ROWS):
            for column in range(KITCHEN_COLUMNS):

                tile = self.layout[row][column]

                sprite_u, sprite_v = SPRITES[tile]

                x = column * TILE_SIZE
                y = BOARD_HEIGHT + row * TILE_SIZE

                pyxel.blt(
                    x,
                    y,
                    0,
                    sprite_u,
                    sprite_v,
                    SPRITE_WIDTH,
                    SPRITE_HEIGHT
                )
