import pygame
from settings import *

class cutscene():
    def __init__(self, screen):
        self.screen = screen
        self.dialogue_font = font
        
        self.dialogue = ["1", "2", "3"]
        self.dialogue_index = 0
        self.dialogue_box = pygame.Rect(50, 570, 900, 140)
        self.dialogue_end = False
        def handle_event(self, event):
            if event.type == pygame.KEYDOWN:
                self.dialogue_index += 1

                if self.dialogue_index >= len(self.dialogue):
                    self.dialogue_end = True
            

        

