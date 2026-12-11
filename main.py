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
        pyxel.playm(0,loop=True)
        #Create the kitchen and the chefs
        self.kitchen = Kitchen()
        self.chef1 = Chef(1, 96, 64, "upper")
        self.chef2 = Chef(2, 96, 128, "lower")
        #Initialize game info.
        self.score = INITIAL_SCORE
        self.level_start_score = self.score
        self.stars = 1
        self.failures = INITIAL_FAILURES
        self.remaining_time = SERVICE_DURATION
        self.state = "start"
        #Structure for  orders.
        self.orders = self.kitchen.orders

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

    def start_next_level(self):
        #Advances to the next level keeping score and failures
        if self.level > 0:
            self.level += 1
        self.total_orders += ORDERS_PER_LEVEL_INCREMENT
        self.orders_spawned = 0
        self.remaining_time = SERVICE_DURATION
        self.level_start_score = self.score
        self.stars = 1
        self.total_frames = 0
        self.frame_counter = 0
        self.next_order_frame = FIRST_ORDER_DELAY * FPS
        #Resets kitchen and chefs
        self.kitchen.reset()
        self.chef1.x, self.chef1.y, self.chef1.held_item = 96, 64, None
        self.chef2.x, self.chef2.y, self.chef2.held_item = 96, 128, None
        self.state = "playing"

    def update(self):
        # Start screen
        if self.state == "start":
            if pyxel.btnp(pyxel.KEY_RETURN):
                self.state = "playing"
            return
        #Stops game logic when it's game over
        if self.state == "game_over":
            return
        #Allows starting next service with space or enter key when the timer ends
        if self.state == "level_end":
            if pyxel.btnp(pyxel.KEY_RETURN) or pyxel.btnp(pyxel.KEY_SPACE):
                self.start_next_level()
            return
        #Updates both chefs
        self.chef1.update(self.kitchen)
        self.chef2.update(self.kitchen)
        #Handles delivery feedback from Kitchen
        if self.kitchen.last_delivery_result is not None:
            status, order = self.kitchen.last_delivery_result
            if status == "success" and order is not None:
                self.score += order.recipe.points
                if order in self.orders:
                    self.orders.remove(order)
            elif status == "failure":
                self.failures += 1
            self.kitchen.last_delivery_result = None

        #Updates all active orders and checks expirations
        for order in list(self.orders):
            order.update()
            if order.has_expired and not order.penalized:
                order.penalized = True
                self.failures += 1
                self.score = max(0, self.score - order.recipe.penalty)
                #Play sound
                pyxel.play(3,2)
                self.orders.remove(order)
        #Checks the game over condition (3 failures)
        if self.failures >= MAX_FAILURES:
            self.calculate_stars()
            self.state = "game_over"
            return
        #Counts total frames and generate orders
        self.total_frames += 1
        self.generate_orders()
        #Updates the service timer
        if self.remaining_time > 0:
            self.frame_counter += 1
            if self.frame_counter >= FPS:
                self.remaining_time -= 1
                self.frame_counter = 0
        #Check end of service when timer reaches 0
        if self.remaining_time <= 0:
            self.orders.clear()
            self.calculate_stars()
            self.state = "level_end"

    def calculate_stars(self):
        #Calculate points earned during this level
        level_score = self.score - self.level_start_score
        #Maximum possible score for this level
        max_score = self.total_orders * 12
        #Calculate stars
        if level_score >= max_score * 0.85:
            self.stars = 3
        elif level_score >= max_score * 0.60:
            self.stars = 2
        else:
            self.stars = 1
    def generate_orders(self):
        #Only spawns up to total_orders for the current level
        if self.orders_spawned >= self.total_orders:
            return
        active_orders = [order for order in self.orders if order.active]
        if self.total_frames >= self.next_order_frame:
            if len(active_orders) < MAX_ORDERS:
                recipe = random.choice(RECIPES)
                new_order = Order(recipe, recipe.time_limit)
                self.orders.append(new_order)
                self.orders_spawned += 1
                #Spread remaining orders evenly across the service duration
                interval = (SERVICE_DURATION * FPS) // self.total_orders
                self.next_order_frame = self.total_frames + interval
            else:
                #Retry next frame if 3 orders are already waiting
                self.next_order_frame = self.total_frames + 1

    def draw(self):
        if self.state == "start":
            pyxel.cls(0)
            pyxel.text(65, 45, "SERVICE RUSH", 7)
            pyxel.text(49, 75, "PRESS ENTER TO START", 10)
            return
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
        #Messages when service ends or its game over
        if self.state == "game_over":
            pyxel.rect(36, 72, 120, 32, 0)
            pyxel.rectb(36, 72, 120, 32, 8)
            pyxel.text(78, 80, "GAME OVER", 8)
            pyxel.text(56, 92, f"FINAL SCORE: {self.score}", 7)

        elif self.state == "level_end":
            pyxel.cls(0)
            pyxel.text(65, 25, "SERVICE COMPLETE!", 10)
            #Show the three stars
            for i in range(3):
                star_sprite = SPRITES["level_star"] if i < self.stars else SPRITES["empty_star"]
                pyxel.blt(
                    72 + i * 16, 45, 0,
                    star_sprite[0], star_sprite[1],
                    SPRITE_WIDTH, SPRITE_HEIGHT,
                    11)
            pyxel.text(75, 75, f"LEVEL: {self.level}", 7)
            pyxel.text(75, 88, f"SCORE: {self.score}", 7)
            pyxel.text(42, 115, "SPACE: NEXT LEVEL", 10)
    def draw_service_board(self):
        TRANSPARENT_COLOR = 11
        pyxel.rect(0, 0, SCREEN_WIDTH, 32, 1)

        #Draws up to 3 active order tickets on the left side (x = 2, 28, 54)
        for index, order in enumerate(self.orders[:MAX_ORDERS]):
            order.draw(2 + index * 26, 2)

        #Draws score label and coin sprite (shifted right to leave room for 3 tickets)
        pyxel.text(83, 4, "SCORE", 7)
        pyxel.blt(
            82, 13, 0,
            SPRITES["small_coin"][0],
            SPRITES["small_coin"][1],
            SPRITE_WIDTH, SPRITE_HEIGHT,
            TRANSPARENT_COLOR
        )
        pyxel.text(98, 19, str(self.score), 7)
        #Draws the lives or failures as hearts
        pyxel.text(118, 4, "LIVES", 7)
        for i in range(HUD_HEARTS):
            heart_sprite = SPRITES["empty_heart"] if i < self.failures else SPRITES["heart"]
            pyxel.blt(
                114 + i * 14,
                13,
                0,
                heart_sprite[0],
                heart_sprite[1],
                SPRITE_WIDTH,
                SPRITE_HEIGHT,
                TRANSPARENT_COLOR
            )

        #Draws a timer icon and remaining time
        minutes = self.remaining_time // 60
        seconds = self.remaining_time % 60
        timer_text = f"{minutes:02d}:{seconds:02d}"
        pyxel.text(163, 4, "TIME", 7)
        clock_sprite = SPRITES["clock"]
        pyxel.blt(
            157, 13, 0,
            clock_sprite[0],
            clock_sprite[1],
            SPRITE_WIDTH, SPRITE_HEIGHT,
            TRANSPARENT_COLOR
        )
        pyxel.text(172, 19, timer_text, 7)

#Creates and starts the game
Game()

