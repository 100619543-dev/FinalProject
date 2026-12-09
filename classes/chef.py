import pyxel
from settings import (
    SPRITE_WIDTH,
    SPRITE_HEIGHT,
    SPRITES,
    PLAYER_SPEED,
    PLAYER_SPRINT_SPEED
)


class Chef:
    # Each one represents a chef controlled by the user, with its movement
    def __init__(self, player_id, x, y, zone):
        # Player identification.
        self.player_id = player_id
        # Position on screen.
        self.x = x
        self.y = y
        # Movement speed.
        self.speed = PLAYER_SPEED
        # Current direction.
        self.direction = "down"
        # Upper or lower kitchen zone.
        self.zone = zone
        # Object carried by the chef.
        self.held_item = None
        self._action_was_pressed = False
        # Select the correct sprite column.
        if self.player_id == 1:
            self.sprite_u = SPRITES["chef1"][0]
        elif self.player_id == 2:
            self.sprite_u = SPRITES["chef2"][0]
        else:
            raise ValueError("player_id must be 1 or 2")

        self.update_sprite()

    def update_sprite(self):
        direction_rows = {
            "down": 0,
            "left": 16,
            "right": 32,
            "up": 48
        }
        self.sprite_v = direction_rows[self.direction]

    def update(self, kitchen):
        # Reads the keyboard input
        dx = 0
        dy = 0
        # Select controls for each player
        if self.player_id == 1:
            if pyxel.btn(pyxel.KEY_W):
                dy -= 1
            if pyxel.btn(pyxel.KEY_S):
                dy += 1
            if pyxel.btn(pyxel.KEY_A):
                dx -= 1
            if pyxel.btn(pyxel.KEY_D):
                dx += 1
            action_pressed = pyxel.btn(pyxel.KEY_LSHIFT)
            sprint_pressed = pyxel.btn(pyxel.KEY_LCTRL)

        else:
            if pyxel.btn(pyxel.KEY_UP):
                dy -= 1
            if pyxel.btn(pyxel.KEY_DOWN):
                dy += 1
            if pyxel.btn(pyxel.KEY_LEFT):
                dx -= 1
            if pyxel.btn(pyxel.KEY_RIGHT):
                dx += 1
            action_pressed = pyxel.btn(pyxel.KEY_RSHIFT)
            sprint_pressed = pyxel.btn(pyxel.KEY_RCTRL)

        if sprint_pressed:
            self.speed = PLAYER_SPRINT_SPEED
        else:
            self.speed = PLAYER_SPEED

        # Update the direction
        if dx != 0 or dy != 0:

            if abs(dx) > abs(dy):
                self.direction = "right" if dx > 0 else "left"
            else:
                self.direction = "down" if dy > 0 else "up"

            self.update_sprite()

        # Normalize diagonal movement
        if dx != 0 and dy != 0:
            dx *= 0.7071
            dy *= 0.7071

        # New position
        new_x = self.x + dx * self.speed
        new_y = self.y + dy * self.speed

        # Check horizontal movement
        if kitchen.can_move(new_x, self.y, self.zone):
            self.x = new_x

        # Check vertical movement
        if kitchen.can_move(self.x, new_y, self.zone):
            self.y = new_y

        # Trigger once the key is pressed and not on every frame
        if action_pressed and not self._action_was_pressed:
            kitchen.interact(self)

        self._action_was_pressed = action_pressed

    #Draws the chef and the dish being carried
    def draw(self):
        TRANSPARENT_COLOR = 11
        pyxel.blt(
            int(self.x),
            int(self.y),
            0,
            self.sprite_u,
            self.sprite_v,
            SPRITE_WIDTH,
            SPRITE_HEIGHT,
            TRANSPARENT_COLOR
        )
        if self.held_item is not None:
            #Draws the dish lower
            self.held_item.x = int(self.x)
            self.held_item.y = int(self.y) + 4
            self.held_item.draw()
