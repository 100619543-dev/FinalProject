import pyxel
from settings import FPS, SPRITES, SPRITE_WIDTH, SPRITE_HEIGHT
class Order:
#Represents a customers order
    def __init__(self, recipe, time_limit):
        #Recipe requested by the customer
        self.recipe = recipe
        #Maximum time available to complete the order
        self.time_limit = time_limit
        #Time elapsed since the order appeared
        self.elapsed_time = 0
        #An order starts as incomplete
        self.completed = False
        #An order starts as active
        self.active = True
        self.penalized = False

    def update(self):
    #Updates the passing time
        if self.active and not self.completed:
            self.elapsed_time += 1
            #Check whether the order has expired
            if self.elapsed_time >= self.time_limit * FPS:
                self.active = False

    def complete(self):
    #Marks the order as completed if it has been completed
        if self.active:
            self.completed = True
            self.active = False

    @property
    def remaining_time(self):
        #Gives the remaining time in seconds for the order
        return max(0, int(self.time_limit - self.elapsed_time / FPS))

    @property
    def has_expired(self):
        #Returns true when the order runs out of time
        return not self.active and not self.completed

    def draw(self, x, y):
        #Draws a single order ticket on the service board
        TRANSPARENT_COLOR = 11
        #Ticket background
        pyxel.rect(x, y, 24, 28, 7)
        pyxel.rectb(x, y, 24, 28, 0)
        # Finished dish icon
        if self.recipe.name in SPRITES:
            u, v = SPRITES[self.recipe.name]
            pyxel.blt(
                x + 7, y + 1, 0,
                u + 3, v + 3,
                10, 10,
                TRANSPARENT_COLOR)
        # Ingredients icons
        for idx, ing_key in enumerate(self.recipe.ingredients[:3]):
            base_name = ing_key.split("_")[0]
            sprite_key = f"{base_name}_whole"
            if sprite_key in SPRITES:
                iu, iv = SPRITES[sprite_key]
                pyxel.blt(
                    x + 2 + idx * 7, y + 12, 0,
                    iu + 5, iv + 5,
                    6, 6,
                    TRANSPARENT_COLOR)
        #Remaining seconds counter (red when < 10s)
        sec = self.remaining_time
        if sec <= 10:
            color = 8
        else:
            color = 0
        pyxel.text(x + 5, y + 22, f"{sec:02d}s", color)
