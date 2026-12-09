import pyxel
from settings import SPRITE_WIDTH, SPRITE_HEIGHT, SPRITES

class Dish:
#Represents a dish in the kitchen
    def __init__(self, x=0, y=0):
        #Position of the dish
        self.x = x
        self.y = y
        #List of ingredients in the dish
        self.ingredients = []
        #Name of recipe if finished
        self.finished_recipe = None

    #Checks if the dish is empty and does not contain a finished recipe
    @property
    def is_empty(self):
        return not self.ingredients and self.finished_recipe is None

    #Checks if the fish contains something, either an ingredient or the finished recipe
    @property
    def is_full(self):
        return not self.is_empty

    #Adds an ingredient if the dish is not finished
    def add_ingredient(self, ingredient):
        if self.finished_recipe is None:
            self.ingredients.append(ingredient)

    #Moves the raw ingredients to a different dish
    def empty_into(self, other_dish):
        if self.finished_recipe is None and other_dish.finished_recipe is None:
            other_dish.ingredients.extend(self.ingredients)
            self.ingredients.clear()

    #Empties dish without destroying it
    def clear(self):
        self.ingredients.clear()
        self.finished_recipe = None

    #Stores the name of the recipe on the dish
    def set_finished(self, recipe_name):
        self.ingredients.clear()
        self.finished_recipe = recipe_name

    def _draw_ingredients(self, x, y, small=False):
        #Draws the ingredients over the dish.
        for index, ingredient in enumerate(self.ingredients[:3]):
            key = ingredient.get_sprite_key()
            if key not in SPRITES:
                continue

            u, v = SPRITES[key]

            if small:
                ingredient_x = x + 8 + (index % 2) * 3
                ingredient_y = y + 8 + (index // 2) * 3
                size = 4
            else:
                ingredient_x = x + (index % 2) * 7
                ingredient_y = y + (index // 2) * 6
                size = 8

            pyxel.blt(
                int(ingredient_x),
                int(ingredient_y),
                0,
                u,
                v,
                size,
                size
            )

    def draw(self):
        #Draws the dish on the station and its ingredient or preparation when possible

        #Selects the sprite of the finished recipe if the dish contains it
        if self.finished_recipe is not None and self.finished_recipe in SPRITES:
            sprite = SPRITES[self.finished_recipe]

        #Uses empty dish sprite as the base for the ingredients
        else:
            sprite = SPRITES["empty_dish"]

        #Draws the base of the dish at its current position
        pyxel.blt(
            int(self.x),
            int(self.y),
            0,
            sprite[0],
            sprite[1],
            SPRITE_WIDTH,
            SPRITE_HEIGHT
        )
        #If the dish is not a finished recipe, it draws its ingredients
        if self.finished_recipe is None:
            self._draw_ingredients(self.x, self.y)


def draw_held(self):
    #Draws a smaller dish so that the chef remains visible.

    if self.finished_recipe is not None and self.finished_recipe in SPRITES:
        sprite = SPRITES[self.finished_recipe]
    else:
        sprite = SPRITES["empty_dish"]

    pyxel.blt(
        int(self.x),
        int(self.y),
        0,
        sprite[0],
        sprite[1],
        8,
        8
    )

    if self.finished_recipe is None:
        self._draw_ingredients(self.x, self.y, small=True)
