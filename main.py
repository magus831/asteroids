# This allows us to use code from 
# the open-source pygame library 
# throughout this file

import pygame
from constants import *
from player import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys

def main():
    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    running = True

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    pew_pew = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (pew_pew, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2) 
    asteroid_field = AsteroidField()

    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
         
        # fill the screen with black to wipe away anything from last frame
        screen.fill("black")
        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                print("Game over!")
                sys.exit() 
                
            for pew in pew_pew:
                if asteroid.collides_with(pew):
                    pew.kill()
                    asteroid.split()

        for pew in pew_pew:
            pew.draw(screen)
            pew.update(dt)

        for thing in drawable:
            thing.draw(screen)


        # flip() the display to put your work on screen
        pygame.display.flip()

        # limit the framerate to 60 FPS
        # dt is delta time in seconds since last frame, used for framerate-independent physics
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
