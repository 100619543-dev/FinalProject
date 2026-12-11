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

from classes.station import Station
from classes.dish import Dish
from classes.ingredient import Ingredient
from classes.recipe import find_recipe

class Kitchen:
    #Stores the kitchen layout and how the chefs can move through it.
    def __init__(self):
        # Defines the kitchen layout using the project figure.
        self.layout = [
            # ROW 0: Upper stations.
            [
                "onion_raw", "egg_raw", "chorizo_raw",
                "worktop", "cutting_table", "worktop",
                "blender", "worktop", "worktop",
                "worktop", "worktop", "serve_table"
            ],
            # ROW 1.
            ["floor"] * 12,
            # ROW 2.
            ["floor"] * 12,
            # ROW 3.
            ["floor"] * 12,
            # ROW 4: Wall and shared stations.
            [
                "wall", "exchange", "wall", "exchange",
                "wall", "bin", "wall", "exchange",
                "wall", "sink", "exchange", "wall"
            ],
            # ROW 5.
            ["floor"] * 12,
            # ROW 6.
            ["floor"] * 12,
            # ROW 7.
            ["floor"] * 12,
            # ROW 8: Lower stations.
            [
                "tomato_raw", "potato_raw", "worktop",
                "worktop", "worktop", "cutting_table",
                "worktop", "pan", "dish_return",
                "dish_stack", "worktop", "worktop"
            ]
        ]

        #Verifies the dimensions of the layout.
        assert len(self.layout) == KITCHEN_ROWS
        for row in self.layout:
            assert len(row) == KITCHEN_COLUMNS
        #Creates a Station object for every station in the kitchen.
        self.stations = {}
        for row in range(KITCHEN_ROWS):
            for column in range(KITCHEN_COLUMNS):
                tile = self.layout[row][column]
                if tile != "floor" and tile != "wall":
                    self.stations[(column, row)] = Station(
                        tile,
                        column * TILE_SIZE,
                        BOARD_HEIGHT + row * TILE_SIZE

                    )
        #Active orders managed by the game
        self.orders = []
        #Stores the result of the last delivery
        self.last_delivery_result = None

    def reset(self):
        #Clears all items from stations and turns off equipment
        for station in self.stations.values():
            station.item = None
            if station.station_type in ("blender", "pan"):
                station.turn_off()
        self.orders.clear()
        self.last_delivery_result = None

    def can_move(self, x, y, zone):
        #Checks horizontal screen boundaries.
        if x < 0 or x + SPRITE_WIDTH > KITCHEN_COLUMNS * TILE_SIZE:
            return False
        #Checks vertical screen boundaries.
        if y < BOARD_HEIGHT or y + SPRITE_HEIGHT > BOARD_HEIGHT + KITCHEN_ROWS * TILE_SIZE:
            return False
        #Selects the allowed rows according to the chef's zone.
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
        bottom_row = int(
            (y + SPRITE_HEIGHT - 1 - BOARD_HEIGHT) // TILE_SIZE
        )

        #Checks the boundaries of the chef's zone.
        if top_row < min_row or bottom_row > max_row:
            return False

        #Checks every tile occupied by the chef.
        for row in range(top_row, bottom_row + 1):
            for column in range(left_column, right_column + 1):

                if self.layout[row][column] != "floor":
                    return False

        return True

    def _target_station(self, chef):
        #Returns the station directly in front of the chef.
        offsets = {
            "up": (0, -1),
            "down": (0, 1),
            "left": (-1, 0),
            "right": (1, 0)
        }
        dx, dy = offsets[chef.direction]
        center_x = chef.x + SPRITE_WIDTH / 2
        center_y = chef.y + SPRITE_HEIGHT / 2
        column = int(
            (center_x + dx * TILE_SIZE) // TILE_SIZE
        )
        row = int(
            (center_y + dy * TILE_SIZE - BOARD_HEIGHT) // TILE_SIZE
        )
        return self.stations.get((column, row))

    def interact(self, chef):
        #Returns the action on the station the chef is facing.
        station = self._target_station(chef)
        if station is None:
            return
        kind = station.station_type
        carried = chef.held_item
        #Chef 1 is the only chef allowed to deliver
        if kind == "serve_table":
            if chef.player_id != 1:
                return
            #Only a full dish can be delivered
            if isinstance(carried, Dish) and carried.is_full:
                #Check whether the dish matches an active order
                matching_order = None
                for order in self.orders:
                    if (
                            order.active
                            and carried.finished_recipe == order.recipe.name):
                        matching_order = order
                        break
                if matching_order is not None:
                    matching_order.complete()
                    self.last_delivery_result = ("success", matching_order)
                    #Play sound
                    pyxel.play(1,1)
                else:
                    self.last_delivery_result = ("failure", None)
                # he delivered dish disappears
                chef.held_item = None
            return
        #Allows Chef 2 to take an empty dish from the dish stack
        if carried is None:
            if kind == "dish_stack" and chef.player_id == 2:
                chef.held_item = Dish()
            #Allows a chef to pick up a dish from a station
            elif isinstance(station.item, Dish):
                chef.held_item = station.item
                station.item = None
            return
        # The chefs can only interact with ingredients when carrying a dish
        if not isinstance(carried, Dish):
            return
        #Takes a preparation out of the blender or pan using a dish
        if kind in ("blender", "pan") and carried.is_empty:
            if station.item is not None:
                carried.ingredients = station.item["ingredients"]
                carried.finished_recipe = station.item["recipe"]
                station.item = None
                station.turn_off()

            return
        #Defines the ingredient provided by each drawer
        drawer_names = {
            "onion_raw": "onion",
            "egg_raw": "egg",
            "chorizo_raw": "chorizo",
            "tomato_raw": "tomato",
            "potato_raw": "potato"
        }

        #Adds one raw ingredient to the dish
        if kind in drawer_names and carried.finished_recipe is None:

            carried.add_ingredient(
                Ingredient(drawer_names[kind])
            )

            return
        #Chops the ingredients that need to be chopped
        if kind == "cutting_table" and carried.ingredients:
            for ingredient in carried.ingredients:
                ingredient.chop()

            #Chopping Sound
            pyxel.play(0,0)
            return

        #Allows chefs to leave a dish or transfer ingredients to another dish on a worktop/exchange
        if kind in ("worktop", "exchange"):
            if station.item is None:
                station.item = carried
                chef.held_item = None
            elif isinstance(station.item, Dish) and carried.is_full:
                carried.empty_into(station.item)
            return

        # Allows throwing food into the bin without losing the dish.
        if kind == "bin" and carried.is_full:
            carried.clear()
            return

        #Processes the ingredients using the blender or the pan
        if kind in ("blender", "pan") and carried.ingredients:
            if station.item is None:
                recipe = find_recipe(carried.ingredients, kind)
                processed = [
                    Ingredient(
                        ingredient.name,
                        state=ingredient.state
                    )
                    for ingredient in carried.ingredients
                ]
                if recipe is None:
                    for ingredient in processed:
                        ingredient.process(kind)

                station.item = {
                    "ingredients": processed,
                    "recipe": recipe.name if recipe is not None else "failed_dish"
                }
                carried.ingredients.clear()
                carried.finished_recipe = None
                station.turn_on()
            return

    def draw(self):
        TRANSPARENT_COLOR = 11

        #Draws the kitchen tiles.
        for row in range(KITCHEN_ROWS):
            for column in range(KITCHEN_COLUMNS):
                tile = self.layout[row][column]
                base_tile = "floor" if tile == "floor" else ("wall" if row == 4 else "worktop")
                bu, bv = SPRITES[base_tile]
                x = column * TILE_SIZE
                y = BOARD_HEIGHT + row * TILE_SIZE
                pyxel.blt(x, y, 0, bu, bv, SPRITE_WIDTH, SPRITE_HEIGHT)

                if tile != base_tile:
                    u, v = SPRITES[tile]
                    pyxel.blt(x, y, 0, u, v, SPRITE_WIDTH, SPRITE_HEIGHT, TRANSPARENT_COLOR)

        #Draws all stations using their current sprite and state.
        for station in self.stations.values():
            station.draw()

            #Draws dishes placed on stations.
            if isinstance(station.item, Dish):
                station.item.x = station.x
                station.item.y = station.y
                station.item.draw()

            #Draws the contents of the blender or pan.
            elif (
                    station.station_type in ("blender", "pan")
                    and station.item is not None
            ):
                recipe_name = station.item["recipe"]
                if recipe_name in SPRITES:
                    u, v = SPRITES[recipe_name]
                    pyxel.blt(
                        station.x,
                        station.y,
                        0,
                        u,
                        v,
                        SPRITE_WIDTH,
                        SPRITE_HEIGHT,
                        TRANSPARENT_COLOR
                    )