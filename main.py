
import pyxel

from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    DISPLAY_SCALE,
    INITIAL_SCORE,
    INITIAL_FAILURES,
    SERVICE_DURATION,
    ASSET_PATH
)
from classes.chef import Chef
from game.kitchen import Kitchen
class Game:
#The main class that coordinates the whole game
    def __init__(self):
        #Initialise Pyxel
        pyxel.init(
            SCREEN_WIDTH,
            SCREEN_HEIGHT,
            title="Service Rush",
            display_scale=DISPLAY_SCALE,
        )

    #Load sprites
        pyxel.load(ASSET_PATH)
        #Create the kitchen and the chefs
        self.kitchen = Kitchen()
        self.chef1 = Chef(1, 96, 64, "upper")
        self.chef2 = Chef(2, 96, 128, "lower")
        #Initialize game info.
        self.score = INITIAL_SCORE
        self.failures = INITIAL_FAILURES
        self.remaining_time = SERVICE_DURATION
        #Basic data structure for  orders.
        self.orders = []
        #Counter used to update the timer
        self.frame_counter = 0
        #Start the game
        pyxel.run(self.update, self.draw)
    def update(self):
        #Update the service timer
        if self.remaining_time > 0:
            self.frame_counter += 1
            #Pyxel runs at 30 frames per second:
            if self.frame_counter >= 30:
                self.remaining_time -= 1
                self.frame_counter = 0
    def draw(self):
    #Draws all of the game elements
        #Clear the screen
        pyxel.cls(0)
        #Draw the kitchen
        self.kitchen.draw()
        #Draw both chefs
        self.chef1.draw()
        self.chef2.draw()
        #Draw the service board
        self.draw_service_board()

    def draw_service_board(self):
        #Background of the service board.
        pyxel.rect(0, 0, SCREEN_WIDTH, 32, 1)
        #Calculate minutes and seconds.
        minutes = self.remaining_time // 60
        seconds = self.remaining_time % 60
        timer_text = f"{minutes:02d}:{seconds:02d}"
        #Draw orders.
        pyxel.text(6, 5, "ORDERS", 7)
        pyxel.text(6, 19, str(len(self.orders)), 7)
        #Draw score.
        pyxel.text(55, 5, "SCORE", 7)
        pyxel.text(55, 19, str(self.score), 7)
        #Draw failures.
        pyxel.text(100, 5, "FAILURES", 7)
        pyxel.text(100, 19, str(self.failures), 7)
        #Draw timer.
        pyxel.text(157, 5, "TIME", 7)
        pyxel.text(157, 19, timer_text, 7)
# Create and start the game.
Game()

