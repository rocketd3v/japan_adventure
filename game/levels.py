
import pygame
import os
from settings import *
from game.cutscene import Cutscene

levels = os.listdir("assets/levels")
levels.remove("level_select.png")
levels.sort()


class level():
    def __init__(self, screen):
        self.level_images = []
        self.cutscene = Cutscene(screen)
        self.cutscene_active = True

        for file in levels:
            image = pygame.image.load(
                os.path.join("assets/levels", file)
            ).convert()

            image = pygame.transform.scale(
                image, (screen_width, screen_height)
            )

            self.level_images.append(image)

    def draw_level(self, level, screen):

        if self.cutscene_active:
            self.cutscene.draw()
        else:
            image = self.level_images[level]
            screen.blit(image, (0, 0))

