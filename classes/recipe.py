#First, define the class
class Recipe:
    def __init__(self, name, ingredients, station):
        #Name of the finished dish
        self.name = name
        #Ingredients required to complete the recipe
        self.ingredients = ingredients
        #Station needed to prepare the recipe
        self.station = station

    def matches(self, ingredients, station):
        #Returns true when equipment and ingredient match
        actual = sorted(f"{item.name}_{item.state}" for item in ingredients)
        return station == self.station and actual == sorted(self.ingredients)


#Defining the game recipes
GAZPACHO = Recipe(
    "gazpacho",
    ["tomato_chopped", "onion_chopped"],
    "blender"
)
TORTILLA = Recipe(
    "tortilla",
    ["potato_chopped", "onion_chopped", "egg_raw"],
    "pan"
)
HUEVOS_ROTOS = Recipe(
    "huevos_rotos",
    ["potato_chopped", "egg_raw", "chorizo_chopped"],
    "pan"
)
RECIPES = [GAZPACHO, TORTILLA, HUEVOS_ROTOS]

def find_recipe(ingredients, station):
    #Returns the matching recipe or none when it's not an existing recipe
    for recipe in RECIPES:
        if recipe.matches(ingredients, station):
            return recipe
    return None