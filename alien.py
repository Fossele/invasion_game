
import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """A class to manage the aliens."""
    def __init__(self, ai_game):
     
     super().__init__()
     """Initialize the ship and set its starting position."""
     self.screen = ai_game.screen
     self.screen_rect = ai_game.screen.get_rect()
     self.settings = ai_game.settings

             # Load the ship image and get its rect.
     self.image = pygame.image.load('alien.bmp')
     self.rect = self.image.get_rect()
     self.rect.midtop = self.screen_rect.midtop

     self.rect.x = self.rect.width
     self.rect.y = self.rect.height

    
     self.x = float(self.rect.x)




   
    def update(self):
      
            self.x += self.settings.alien_speed * self.settings.fleet_direction
            self.rect.x = self.x

    
    def check_edges(self):
        """Return True if alien is at any edge of screen."""
        screen_rect = self.screen.get_rect()
           
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)
    

    """
        # Start each new ship at the bottom center of the scr
  
   
   

     self.moving_right = False
     self.moving_left = False

    def update(self):
     if self.moving_right and self.rect.right < self.screen_rect.right:
        self.x += self.settings.ship_speed
     if self.moving_left  and self.rect.left > 0:
        self.x -= self.settings.ship_speed

     self.rect.x = self.x 
     """
    def  blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)