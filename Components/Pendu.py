import pygame
import os

class Pendu:
    def __init__(self, surface):
        self.surface = surface
        self.folder = r"C:\Users\woter\LaPlateforme\Pendu\src\pendu" 
        self.pendu_objects = {}
        self.positions = {}
        self.parts_sequence = []  
        self.load_parts()
    
    def load_parts(self):
        def load(img_name):
            path = os.path.join(self.folder, img_name)
            img = pygame.image.load(path).convert_alpha()
            return img
        
        self.pendu_objects = {
            'background': load("BackgroundPendu.png"),
            'base':       load("pendu.png"),          
            'torso':      load("torso_part.png"),
            'hand5':      load("five_part_hand.png"),
            'hand6':      load("six_part_hand.png"),
            'hand7':      load("seven_part_hand.png"),
            'leg1':       load("first_leg.png"),
            'leg2':       load("second_leg.png"),
        }
        self.positions = {
            'base':       (150, 50),   
            'leg1':       (110, 80),
            'leg2':       (125, 62),
            'torso':      (120, 180),
            'hand5':      (85, 190),
            'hand6':      (150, 200),
            'hand7':      (120, 255),
        }
        self.parts_sequence = [
            'leg1',
            'torso',    
            'leg2',     
            'hand5',    
            'hand6',    
            'hand7',      
        ]
        self.max_lives = len(self.parts_sequence)
    
    def place_background(self):
        path = r"C:\Users\woter\LaPlateforme\Pendu\src\pendu\BackgroundPendu.png"
        background_img = pygame.image.load(path).convert_alpha()  
        background_img = pygame.transform.scale(background_img, (350, 600))
        self.surface.blit(background_img, (0, 0))
    
    def build_pendu(self, lives):
        self.surface.blit(self.pendu_objects['base'], self.positions['base'])
        errors = self.max_lives - lives
        
        for i in range(min(errors, len(self.parts_sequence))):
            part_key = self.parts_sequence[i]
            pos = self.positions.get(part_key, (0, 0))
            self.surface.blit(self.pendu_objects[part_key], pos)