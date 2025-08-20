import pygame 
import random
from circleshape import *
from constants import *

# Asteroid is a class that inherits from CircleShape.
# This means it gets all the properties and methods of CircleShape
# and can add its own specific ones.
class Asteroid(CircleShape):
    # The __init__ method is the constructor for the Asteroid class.
    # It takes x and y coordinates and a radius to set its initial state.
    def __init__(self, x, y, radius):
        # Calls the constructor of the parent class (CircleShape)
        # to properly initialize the asteroid's position and radius.
        super().__init__(x, y, radius)

    # The draw method is responsible for rendering the asteroid on the screen.
    # It overrides the placeholder method in CircleShape.
    def draw(self, screen):
        # Uses Pygame's draw.circle function to draw a white circle
        # at the asteroid's position with its specified radius.
        pygame.draw.circle(screen, "white", self.position, int(self.radius), width=2)

    # The update method handles the asteroid's movement logic.
    # It overrides the placeholder method in CircleShape.
    # dt is the time passed since the last frame.
    def update(self, dt):
        # Updates the asteroid's position based on its velocity and the delta time.
        # This ensures the movement is smooth and independent of the frame rate.
        self.position = self.position + (self.velocity * dt)
    
    # The split method handles what happens when an asteroid is hit.
    def split(self):
        # 'kill' is a method from pygame.sprite.Sprite that removes the sprite
        # from all its groups. This effectively removes the current asteroid from the game.
        self.kill()
        
        # Checks if the asteroid is already at its minimum size.
        # If it is, it can't split further, so the method ends.
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        # Chooses a random angle to rotate the new asteroids' velocities.
        random_angle = random.uniform(20, 50)
        # Creates the velocity vector for the first new asteroid by rotating
        # the original velocity by the random angle.
        first_velocity = self.velocity.rotate(random_angle)
        # Creates the velocity vector for the second new asteroid by rotating
        # the original velocity by the negative of the random angle.
        second_velocity = self.velocity.rotate(-random_angle)
        # Calculates the radius of the new, smaller asteroids.
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Creates two new Asteroid instances at the same position as the original asteroid.
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)

        # Sets the velocity for each new asteroid, increasing the speed slightly
        # to make the game more challenging and dynamic.
        asteroid1.velocity = first_velocity * 1.2
        asteroid2.velocity = second_velocity * 1.2