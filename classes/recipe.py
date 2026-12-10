#First, define the class
class Recipe:
    def __init__(self, name, ingredients, station, points, time_limit, penalty):
        #Name of the finished dish
        self.name = name
        #Ingredients required to complete the recipe
        self.ingredients = ingredients
        #Station needed to prepare the recipe
        self.station = station
        #Points earned when order is completed
        self.points = points
        #Time allowed to complete the order
        self.time_limit = time_limit
        #Points deducted if the order expires
        self.penalty = penalty

    def matches(self, ingredients, station):
        #Returns true when equipment and ingredient match
        actual = sorted(f"{item.name}_{item.state}" for item in ingredients)
        return station == self.station and actual == sorted(self.ingredients)


#Defining the game recipes
from settings import (
    GAZPACHO_POINTS,
    GAZPACHO_TIME_LIMIT,
    GAZPACHO_PENALTY,
    TORTILLA_POINTS,
    TORTILLA_TIME_LIMIT,
    TORTILLA_PENALTY,
    HUEVOS_ROTOS_POINTS,
    HUEVOS_ROTOS_TIME_LIMIT,
    HUEVOS_ROTOS_PENALTY
)
GAZPACHO = Recipe(
    "gazpacho",
    ["tomato_chopped", "onion_chopped"],
    "blender",
    GAZPACHO_POINTS,
    GAZPACHO_TIME_LIMIT,
    GAZPACHO_PENALTY
)
TORTILLA = Recipe(
    "tortilla",
    ["potato_chopped", "onion_chopped", "egg_raw"],
    "pan",
    TORTILLA_POINTS,
    TORTILLA_TIME_LIMIT,
    TORTILLA_PENALTY
)
HUEVOS_ROTOS = Recipe(
    "huevos_rotos",
    ["potato_chopped", "egg_raw", "chorizo_chopped"],
    "pan",
    HUEVOS_ROTOS_POINTS,
    HUEVOS_ROTOS_TIME_LIMIT,
    HUEVOS_ROTOS_PENALTY
)
RECIPES = [GAZPACHO, TORTILLA, HUEVOS_ROTOS]

def find_recipe(ingredients, station):
    #Returns the matching recipe or none when it doesn't exist
    for recipe in RECIPES:
        if recipe.matches(ingredients, station):
            return recipe
    return None
