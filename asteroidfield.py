import pygame
import random
from asteroid import Asteroid
from constants import *


# AsteroidField inherits from pygame.sprite.Sprite, which allows it to be used within Pygame's sprite groups.
class AsteroidField(pygame.sprite.Sprite):
    # 'edges' is a class variable that holds information about the four screen edges.
    # Each inner list represents an edge and contains:
    # 1. A Pygame Vector2 representing the direction the asteroid will move from that edge.
    # 2. A lambda function that generates a random starting position along that edge.
    edges = [
        # Right direction, from the left edge.
        [
            pygame.Vector2(1, 0),
            lambda y: pygame.Vector2(-ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT),
        ],
        # Left direction, from the right edge.
        [
            pygame.Vector2(-1, 0),
            lambda y: pygame.Vector2(
                SCREEN_WIDTH + ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT
            ),
        ],
        # Down direction, from the top edge.
        [
            pygame.Vector2(0, 1),
            lambda x: pygame.Vector2(x * SCREEN_WIDTH, -ASTEROID_MAX_RADIUS),
        ],
        # Up direction, from the bottom edge.
        [
            pygame.Vector2(0, -1),
            lambda x: pygame.Vector2(
                x * SCREEN_WIDTH, SCREEN_HEIGHT + ASTEROID_MAX_RADIUS
            ),
        ],
    ]

    def __init__(self):
        # Calls the constructor of the parent class (pygame.sprite.Sprite).
        # This is necessary to properly initialize the sprite object.
        # It also adds this instance to any sprite groups specified in self.containers.
        pygame.sprite.Sprite.__init__(self, self.containers)
        # 'spawn_timer' keeps track of how much time has passed since the last asteroid spawn.
        self.spawn_timer = 0.0

    # 'spawn' is a method that creates a new Asteroid object.
    def spawn(self, radius, position, velocity):
        # Creates a new asteroid with the given radius and position.
        asteroid = Asteroid(position.x, position.y, radius)
        # Sets the asteroid's velocity to the provided value.
        asteroid.velocity = velocity

    # 'update' is called every frame to handle the logic of the asteroid field.
    # 'dt' is the delta time, which helps make the game run at the same speed on any computer.
    def update(self, dt):
        # Adds the time passed since the last frame to the spawn timer.
        self.spawn_timer += dt

        # Checks if enough time has passed to spawn a new asteroid.
        if self.spawn_timer > ASTEROID_SPAWN_RATE:

            # Resets the timer to 0 after spawning.
            self.spawn_timer = 0

            # Selects one of the four edges at random to spawn the new asteroid from.
            edge = random.choice(self.edges)
            # Chooses a random speed for the asteroid.
            speed = random.randint(40, 100)
            # Calculates the base velocity using the chosen edge's direction and the random speed.
            velocity = edge[0] * speed
            # Rotates the velocity vector by a small random angle
            # to make the asteroid's movement more varied.
            velocity = velocity.rotate(random.randint(-30, 30))
            # Calculates the starting position using the edge's lambda function
            # and a random float between 0 and 1.
            position = edge[1](random.uniform(0, 1))
            # Chooses a random size (kind) for the asteroid.
            kind = random.randint(1, ASTEROID_KINDS)
            # Calls the spawn method to create the new asteroid.
            self.spawn(ASTEROID_MIN_RADIUS * kind, position, velocity)