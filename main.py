from logger import log_state, log_event
import pygame
import sys
from constants import *
from player import *
from asteroidfield import *

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)    
    Shot.containers = (updatable, drawable, shots)

    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    asteroidfield = AsteroidField()

    
    while True:
        log_state()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                ctrl_held = event.mod & pygame.KMOD_CTRL
                if ctrl_held and event.key == pygame.K_q:
                    pygame.event.post(pygame.event.Event(pygame.QUIT))

        #Updating
        updatable.update(dt)
        for body in asteroids:
            if body.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        
        for body in asteroids:
            for shot in shots:
                if body.collides_with(shot):
                    log_event("asteroid_shot")
                    body.split()
                    shot.kill()


        #Rendering
        screen.fill("black") 
        for sprite in drawable:
            sprite.draw(screen)
            
        pygame.display.flip()
        dt = clock.tick(60) / 1000            

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
