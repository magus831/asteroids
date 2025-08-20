import pygame
from circleshape import *
from constants import *

# Shot is a class that inherits from CircleShape.
# This means it gets all the properties and methods of CircleShape
# and can add its own specific ones.
class Shot(CircleShape):
    # The __init__ method is the constructor for the Shot class.
    # It takes x and y coordinates to set the initial position.
    def __init__(self, x, y):
        # Calls the constructor of the parent class (CircleShape)
        # to initialize the shot's position and radius.
        # It passes the x and y coordinates and the predefined SHOT_RADIUS constant.
        super().__init__(x, y, SHOT_RADIUS)
        # Initializes the shot's velocity as a new zero vector.
        self.velocity = pygame.Vector2()

    # The draw method is responsible for rendering the shot on the screen.
    # It overrides the placeholder method in CircleShape.
    def draw(self, screen):
        # Uses Pygame's draw.circle function to draw a white circle
        # at the shot's position with its specified radius.
        pygame.draw.circle(screen, "white", self.position, int(self.radius), width=2)

    # The update method handles the shot's movement logic.
    # It overrides the placeholder method in CircleShape.
    # dt is the time passed since the last frame.
    def update(self, dt):
        # Updates the shot's position based on its velocity and the delta time.
        # This ensures the movement is smooth and independent of the frame rate.
        self.position = self.position + (self.velocity * dt)