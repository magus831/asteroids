import pygame 
from circleshape import *
from constants import * 
from shot import *

# This class defines the player's spaceship. It inherits from CircleShape
# to use its basic properties like position and radius.
class Player(CircleShape):
    # The constructor for the Player class. It sets up the player's initial state.
    def __init__(self, x, y):
        # Calls the constructor of the parent class, CircleShape,
        # to set the initial position and the player's size.
        super().__init__(x, y, PLAYER_RADIUS)
        # Initializes the player's rotation angle, starting at 0.
        self.rotation = 0
        # Adds the player sprite to the appropriate sprite groups for updating and drawing.
        self.add(*Player.containers)
        # Initializes a timer to control how often the player can shoot.
        self.shoot_timer = 0
        

    # This method generates the three points of the player's triangular shape for drawing.
    def triangle(self):
        # Creates a vector pointing "forward" and rotates it based on the player's current rotation.
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        # Creates a vector pointing "right" relative to the player's orientation and scales it.
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        # Calculates the front point of the triangle.
        a = self.position + forward * self.radius
        # Calculates the back-left point of the triangle.
        b = self.position - forward * self.radius - right
        # Calculates the back-right point of the triangle.
        c = self.position - forward * self.radius + right
        # Returns a list of the three points to be used for drawing.
        return [a, b, c]
    
    # This method handles the player's rotation.
    def rotate(self, dt):
        # Changes the player's rotation angle based on the turn speed and the time passed (dt).
        self.rotation = self.rotation + (PLAYER_TURN_SPEED * dt)
    
    # This method is called every frame to update the player's state based on user input.
    def update(self, dt):
        # Gets the state of all keyboard keys to check for user input.
        keys = pygame.key.get_pressed()
        # Decreases the shoot timer by the time passed since the last frame.
        self.shoot_timer -= dt

        # Checks for 'A' or 'left arrow' key presses to rotate left.
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rotate(-dt)
        # Checks for 'D' or 'right arrow' key presses to rotate right.
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rotate(dt)
        # Checks for 'W' or 'up arrow' key presses to move forward.
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move(dt)
        # Checks for 'S' or 'down arrow' key presses to move backward.
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move(-dt)
        # Checks for the 'spacebar' key press to shoot.
        if keys[pygame.K_SPACE]:
            self.shoot(dt)
        
    # This method handles the player's movement.
    def move(self, dt):
        # Creates a vector representing the direction the player is facing based on their rotation.
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        # Updates the player's position by adding the forward vector scaled by speed and dt.
        self.position += forward * PLAYER_SPEED * dt

    # This method handles the player shooting.
    def shoot(self, dt):
        # Checks if the shoot timer is still active. If it is, the player cannot shoot yet.
        if self.shoot_timer > 0:
            return
        # Resets the timer to the cooldown period, preventing rapid-fire shooting.
        self.shoot_timer = PLAYER_SHOOT_COOLDOWN
        
        # Creates a new instance of the Shot class at the player's current position.
        new_shot = Shot(self.position.x, self.position.y)
        # Sets the new shot's velocity to match the player's direction and speed.
        new_shot.velocity = pygame.Vector2(0,1).rotate(self.rotation) * (PLAYER_SHOOT_SPEED)