import pygame
from pygame import Surface, Color
from pathlib import Path
import random 

class Input:
    def __init__(self, word:str, surface: Surface):
        self.word = word
        self.surface = surface
        self.decrypted_word = "_"*len(word)
        
        self.block_wight = 40
        self.block_heght = 10
        self.spacing = 20 
        images_folder = Path(r"C:/Users/woter/LaPlateforme/Pendu/src/images")

        try:
            self.images_paths = [str(p) for p in images_folder.glob("*.png")]
            self.images_paths.sort() 
            print(self.images_paths)
        except Exception as e:
            print("ERRROR:", e)
            self.images_paths = []
            
        self.font = pygame.font.Font(None, 50) 
        self.decrypted_list = ["_"] * len(self.word)
        self.surface.fill((6, 76, 128))
        self.update_display("", self.decrypted_list, 0)
    
    def update_display(self, char: str, decrypted_list: list, lives: int) -> tuple[list, int]:
        char = char.lower()
        word_lower = self.word.lower()
        
        found = False
        for i in range(len(self.word)):
            if word_lower[i] == char:
                decrypted_list[i] = self.word[i] 
                found = True
        
        if not found:
            lives -= 1  
        self.surface.fill((6, 76, 128)) 
        
        for i in range(len(self.word)):
            x = i * 55 + self.spacing
            
            
            if self.images_paths:
                image_above = pygame.image.load(random.choice(self.images_paths)).convert_alpha()
                image_above = pygame.transform.scale(image_above, (40, 40))
                self.surface.blit(image_above, (x, 10))
            block_rect = pygame.Rect(x, 80, 40, 10)
            pygame.draw.rect(self.surface, (30, 11, 11), block_rect)  
            
            display_char = decrypted_list[i]
            if display_char == "_":
                text = self.font.render("_", True, (255, 255, 255))
            else:
                text = self.font.render(display_char, True, (255, 255, 255))
            text_rect = text.get_rect(center=(x + 20, 55))
            self.surface.blit(text, text_rect)
        
        return decrypted_list, lives
        
        pass
    