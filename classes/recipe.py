#First, define the class
class Recipe:
    def __init__(self, name, ingredients, station):
        #Name of the finished dish
        self.name = name
        #Ingredients required to complete the recipe
        self.ingredients = ingredients
        #Station needed to prepare the recipe
        self.station = station
    def check_ingredients(self, available_ingredients):
    #Checks whether required elements are available
        return all(
            ingredient in available_ingredients
            for ingredient in self.ingredients
        )
#Defining the game recepies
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
