import pyxel
from settings import FPS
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
    def get_remaining_time(self):
        #Gives the remaining time for the order
        return max(0, self.time_limit - self.elapsed_time / FPS)
    def has_expired(self):
        # Returns True if the order has run out of time
        return not self.active and not self.completed