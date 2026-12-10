import random
import pyxel
from classes.order import Order
from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    DISPLAY_SCALE,
    INITIAL_SCORE,
    INITIAL_FAILURES,
    SERVICE_DURATION,
    ASSET_PATH,
    SPRITES,
    HUD_HEARTS,
    FPS,
    SPRITE_HEIGHT,
    SPRITE_WIDTH,
    BOARD_HEIGHT,
    INITIAL_LEVEL,
    MAX_ORDERS,
    MAX_FAILURES,
    FIRST_ORDER_DELAY,
    INITIAL_ORDERS_PER_LEVEL,
    ORDERS_PER_LEVEL_INCREMENT
)
from classes.recipe import GAZPACHO, TORTILLA, HUEVOS_ROTOS
from classes.recipe import RECIPES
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
        self.state = "playing"
        #Basic data structure for  orders.
        self.orders = []

        #Sprint 4: Levels and orders
        self.level = INITIAL_LEVEL
        self.orders_spawned = 0
        self.total_orders = INITIAL_ORDERS_PER_LEVEL
        self.total_frames = 0
        self.next_order_frame = FIRST_ORDER_DELAY * FPS

        #Counter used to update the timer
        self.frame_counter = 0
        #Start the game
        pyxel.run(self.update, self.draw)

    def update(self):
        #Update both chefs
        self.chef1.update(self.kitchen)
        self.chef2.update(self.kitchen)
        #Update all active orders
        for order in self.orders:
            order.update()
        #Count total frames
        self.total_frames += 1

        #Generate new orders when it is time
        self.generate_orders()
        # Update the  timer
        if self.remaining_time > 0:
            self.frame_counter += 1
            if self.frame_counter >= FPS:
                self.remaining_time -= 1
                self.frame_counter = 0


    def generate_orders(self):
        # Check how many orders are currently active
        active_orders = [order for order in self.orders if order.active]

        # Check if it is time to generate another order
        if self.total_frames >= self.next_order_frame:
            # Do not exceed the maximum number of waiting orders
            if len(active_orders) < MAX_ORDERS:
                # Choose a random recipe
                recipe = random.choice(RECIPES)

                # Create and add the new order
                new_order = Order(recipe, recipe.time_limit)
                self.orders.append(new_order)

                # Count the generated order
                self.orders_spawned += 1

                # Calculate the interval between orders
                interval = (SERVICE_DURATION * FPS) // self.total_orders

                # Schedule the next order
                self.next_order_frame = self.total_frames + interval

    def draw(self):
    #Draws all game elements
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
        #Draws the boards background
        pyxel.rect(0, 0, SCREEN_WIDTH, BOARD_HEIGHT, 1)
        #Calculate minutes and seconds
        minutes = self.remaining_time // 60
        seconds = self.remaining_time % 60
        timer_text = f"{minutes:02d}:{seconds:02d}"
        #Draw orders.
        pyxel.text(4, 4, "ORDERS", 7)
        pyxel.text(4, 19, str(len(self.orders)), 7)
        #Draw score label and coin sprite.
        pyxel.text(43, 4, "SCORE", 7)
        pyxel.blt(
            43, 13, 0,
            SPRITES["small_coin"][0],
            SPRITES["small_coin"][1],
            SPRITE_WIDTH, SPRITE_HEIGHT
        )
        pyxel.text(62, 19, str(self.score), 7)
        #Draw each failure as a hearts
        pyxel.text(99, 4, "LIVES", 7)
        for i in range(HUD_HEARTS):
            if i < self.failures:
                heart_sprite = SPRITES["empty_heart"]
            else:
                heart_sprite = SPRITES["heart"]
            pyxel.blt(
                99 + i * 16,
                13,
                0,
                heart_sprite[0],
                heart_sprite[1],
                SPRITE_WIDTH,
                SPRITE_HEIGHT,
            )
        #Draw timer icon and remaining time
        pyxel.text(158, 4, "TIME", 7)
        clock_sprite = SPRITES["clock"]
        pyxel.blt(
            157, 13, 0,
            clock_sprite[0],
            clock_sprite[1],
            16, 16
        )
        pyxel.text(173, 19, timer_text, 7)

#Creates and starts the game
Game()

