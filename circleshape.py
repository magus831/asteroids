import pygame

# Base class for game objects
# This class inherits from pygame.sprite.Sprite,
# which gives it all the basic functionality of a Pygame sprite,
# like being able to be added to sprite groups.
class CircleShape(pygame.sprite.Sprite):

    # Constructor. Pass in its x and y position and radius
    # The __init__ method is called when a new instance of this class is created.
    def __init__(self, x, y, radius):
        # Checks if the class has a 'containers' attribute.
        # This is a common Pygame pattern for automatically adding new sprites
        # to specified sprite groups.
        if hasattr(self, "containers"):
            # Calls the constructor of the parent class (pygame.sprite.Sprite)
            # and passes in the containers.
            super().__init__(self.containers)
        else:
            # If no containers are specified, it just calls the parent constructor without them.
            super().__init__()

        # Creates a Pygame Vector2 to store the object's position.
        self.position = pygame.Vector2(x, y)
        # Creates a Pygame Vector2 for the object's velocity, initially set to zero.
        self.velocity = pygame.Vector2(0, 0)
        # Stores the object's radius.
        self.radius = radius

    def draw(self, screen):
        # 'draw' is a method for rendering the object on the screen.
        # sub-classes must override
        # This implementation is a placeholder and should be replaced by subclasses
        # with their specific drawing logic.
        pygame.draw.polygon(screen, "white", self.triangle(), width=2)

    def update(self, dt):
        # 'update' is a method for handling the object's logic (e.g., movement).
        # sub-classes must override
        # This is a placeholder and should be overridden by subclasses.
        pass

    def collides_with(self, other):
        # 'collides_with' checks if this object is colliding with another object.
        # It assumes the other object also has 'position' and 'radius' attributes.
        # Calculates the distance between the center of this object and the other object.
        distance = pygame.math.Vector2.distance_to(self.position, other.position)
        # Returns True if the distance is less than or equal to the sum of their radii,
        # indicating a collision. Otherwise, returns False.
        return distance <= (self.radius + other.radius)