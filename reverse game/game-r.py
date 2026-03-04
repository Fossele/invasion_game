import sys
import pygame
from settin import Settings
from shi import Ship


class  AlienInvasion:

    pygame.init()

    def __init__(self):
       self.settings = Settings()
       self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
       self.settings.screen_heigth = self.screen.get_rect().height
       self.settings.screen_width = self.screen.get_rect().width
       self.clock = pygame.time.Clock()
       self.ship = Ship(self)
      
       

       pygame.display.set_caption("Alien invasion!!!")
       


    def run_game(self):
       #this is the loop that will be making the game run until the quit event
       while True:
          self._check_events()
          self._update_screen()
          
          
          #This next line make the most recent change in the game visible
          self.clock.tick(60)

    def _check_events(self):
        for event in pygame.event.get():
        
             if event.type == pygame.QUIT:
                sys.exit()
             elif event.type == pygame.KEYDOWN:
                   self._check_keydown_events(event)

             elif event.type == pygame.KEYUP:    
                   self._check_keyup_events(event)                   
                  
                 
    def _check_keydown_events(self , event):
        if event.key == pygame.K_UP:
                    self.ship.moving_up = True
        elif event.key ==pygame.K_DOWN:
                     self.ship.moving_down = True 
        elif event.key == pygame.K_q:
                   sys.exit()
      

    def _check_keyup_events(self , event):
            if event.key == pygame.K_UP:
                        self.ship.moving_up = False
            if event.key ==pygame.K_DOWN:
                        self.ship.moving_down = False  



    def _update_screen(self):
          self.screen.fill(self.settings.bg_color)
          self.ship.blitme()
          self.ship.update()
          pygame.display.flip()


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
