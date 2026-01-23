import pygame
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from Components.Input import Input
from Components.Pendu import Pendu


def create_app():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True
    screen.fill("purple")
    #Input Surface
    my_surface = pygame.Surface((500,100))
    my_surface.fill((6, 76, 128))
    input_instance = Input("Hello",my_surface) 
    
    #
    my_surface = pygame.Surface((350,100))
    my_surface.fill((255,255,0))
    screen.blit(my_surface, (20, 20))
    i3 = Input("H",my_surface) 
    
    #Hand Man Surface
    pendu_surface = pygame.Surface((350,600))
    pendu_surface.fill((255,255,0))
    screen.blit(my_surface, (820, 20))
    i2 = Input("H",my_surface) 
    
    #
    pendu = Pendu(pendu_surface)
    pendu.place_background()
    
    lives = 6
    pendu.build_pendu(lives)  
    
    screen.blit(pendu_surface, (820, 20))
    #
    game_over = False
    win = False
    
    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and not game_over:
                if event.unicode.isalpha():
                    char = event.unicode     
                    input_instance.decrypted_list, lives = input_instance.update_display(char, input_instance.decrypted_list, lives)
                    
                    pendu.build_pendu(lives) 
                    
                    if "_" not in input_instance.decrypted_list:
                        win = True
                        game_over = True
                        
                    elif lives <= 0:
                        win = False
                        game_over = True
        
        screen.fill("purple")  
        
        screen.blit(input_instance.surface, (20, 600))  
        screen.blit(pendu_surface, (820, 20))           
        
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
create_app()