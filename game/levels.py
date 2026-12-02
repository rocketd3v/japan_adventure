
import pygame
import os
from settings import *
from game.cutscene import cutscene


class level:
    def __init__(self, screen):
        self.screen = screen

        self.level_images = []

        level_files = sorted(
            file for file in os.listdir("assets/levels")
            if file != "level_select.png"
        )

        for file in level_files:
            image = pygame.image.load(
                os.path.join("assets/levels", file)
            ).convert()

            image = pygame.transform.scale(
                image, (screen_width, screen_height)
            )

            self.level_images.append(image)

        self.cutscene = cutscene(screen)
        self.cutscene_active = True
        self.completed = False

        # Platform collision rectangles
        self.platforms = [
            pygame.Rect(0, 660, 1000, 90),
            pygame.Rect(190, 575, 130, 20),
            pygame.Rect(390, 535, 130, 20),
            pygame.Rect(590, 505, 130, 20),
            pygame.Rect(770, 475, 150, 22)
        ]

        # Load sushi image
        self.sushi_image = pygame.image.load(
            "assets/sushi.png"
        ).convert_alpha()

        self.sushi_image = pygame.transform.scale(
            self.sushi_image, (64, 64)
        )

        self.goal = pygame.Rect(813, 411, 64, 64)

        self.completion_font = pygame.font.Font(font, 45)

    def reset(self, player):
        self.cutscene = cutscene(self.screen)
        self.cutscene_active = True
        self.completed = False

        player.reset(70, 596)

    def handle_event(self, event, player):
        if self.cutscene_active:
            self.cutscene.handle_event(event)

            if self.cutscene.dialogue_end:
                self.cutscene_active = False

        elif self.completed:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    self.reset(player)

        else:
            player.handle_event(event)

    def update(self, dt, player):
        if self.cutscene_active or self.completed:
            return

        player.movement(dt, self.platforms)

        self.check_completion(player)

    def draw_level(self, screen, player):
        screen.blit(self.level_images[0], (0, 0))

        screen.blit(
            self.sushi_image,
            self.goal.topleft
        )

        player.draw(screen)

        if self.cutscene_active:
            self.cutscene.draw()

        if self.completed:
            overlay = pygame.Surface(
                (screen_width, screen_height),
                pygame.SRCALPHA
            )

            overlay.fill((0, 0, 0, 150))
            screen.blit(overlay, (0, 0))

            text = self.completion_font.render(
                "Level Complete!",
                True,
                (255, 255, 255)
            )

            text_rect = text.get_rect(
                center=(screen_width // 2, screen_height // 2 - 20)
            )

            screen.blit(text, text_rect)

            prompt = pygame.font.Font(font, 22).render(
                "Press R to play again",
                True,
                (255, 255, 255)
            )

            prompt_rect = prompt.get_rect(
                center=(screen_width // 2, screen_height // 2 + 40)
            )

            screen.blit(prompt, prompt_rect)

    def check_completion(self, player):
        if player.rect().colliderect(self.goal):
            self.completed = True
