# This allows us to use code from the open-source pygame library throughout this file
import pygame
from constants import *
from player import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys

def main():
    # Initializes all the imported pygame modules and makes them ready to use. 
    # pygame setup
    pygame.init()
    # Sets up a new window for the game with the specified width and height.
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # Creates an object to help manage the game's frame rate.
    clock = pygame.time.Clock()
    dt = 0
    # A boolean to control the main game loop.
    running = True

    # Creates different sprite groups to manage game objects.
    # 'updatable' for objects that need to have their state updated each frame.
    updatable = pygame.sprite.Group()
    # 'drawable' for objects that need to be drawn on the screen.
    drawable = pygame.sprite.Group()
    # 'asteroids' specifically for all asteroid objects.
    asteroids = pygame.sprite.Group()
    # 'pew_pew' for all the player's shots or projectiles.
    pew_pew = pygame.sprite.Group()

    # Assigns the sprite groups to the containers class variables
    # for each game object type. This tells new instances of these
    # classes which groups to automatically add themselves to.
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (pew_pew, updatable, drawable)

    # Creates an instance of the Player class at the center of the screen.
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2) 
    # Creates an instance of the AsteroidField class, which manages asteroid spawning.
    asteroid_field = AsteroidField()

    # The main game loop.
    # pygame.QUIT event means the user clicked X to close your window
    while running:
        # Checks for user input and events.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                # If the user clicks the close button, the game quits.
                return
         
        # Fills the screen with black to clear the previous frame's drawings.
        screen.fill("black")
        # Calls the update method for all objects in the 'updatable' group.
        updatable.update(dt)

        # Checks for collisions between the player and any asteroids.
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                print("Game over!")
                # If a collision occurs, the game ends.
                sys.exit() 
                
            # Checks for collisions between asteroids and shots.
            for pew in pew_pew:
                if asteroid.collides_with(pew):
                    # If a collision occurs, the shot is removed from the game.
                    pew.kill()
                    # The asteroid is split into smaller pieces.
                    asteroid.split()

        # Updates and draws the shots on the screen.
        for pew in pew_pew:
            pew.draw(screen)
            pew.update(dt)

        # Draws all the objects in the 'drawable' group on the screen.
        for thing in drawable:
            thing.draw(screen)

        # Updates the full display to show what has been drawn.
        # flip() the display to put your work on screen
        pygame.display.flip()

        # Calculates the time passed since the last frame.
        # limit the framerate to 60 FPS
        # dt is delta time in seconds since last frame, used for framerate-independent physics
        dt = clock.tick(60) / 1000

# This ensures the main function runs only when the script is executed directly.
if __name__ == "__main__":
    main()