
import pygame
from settings import (
    screen_width,
    screen_height,
    font,
    pink,
    black
)


class level_select:
    def __init__(self):
        self.selected_level = 0
        self.level_rects = []

        self.text = pygame.font.Font(font, 32)
        self.title = pygame.font.Font(font, 58)

        self.background = pygame.image.load(
            "assets/levels/level_select.png"
        ).convert()

        self.background = pygame.transform.scale(
            self.background,
            (screen_width, screen_height)
        )

    def keyboard_navigate(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                return 0

    def mouse_select(self, event):
        if event.type == pygame.MOUSEMOTION:
            mouse_pos = pygame.mouse.get_pos()

            for index, rect in enumerate(self.level_rects):
                if rect.collidepoint(mouse_pos):
                    self.selected_level = index

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                mouse_pos = pygame.mouse.get_pos()

                for index, rect in enumerate(self.level_rects):
                    if rect.collidepoint(mouse_pos):
                        return index

    def draw(self, screen):
        screen.blit(self.background, (0, 0))

        title_surface = self.title.render(
            "Choose a level",
            True,
            black
        )

        title_rect = title_surface.get_rect(
            center=(screen_width // 2, 150)
        )

        screen.blit(title_surface, title_rect)

        self.level_rects = []

        text_surface = self.text.render(
            "Tutorial",
            True,
            pink if self.selected_level == 0 else black
        )

        text_rect = text_surface.get_rect(
            center=(screen_width // 2, screen_height // 2)
        )

        self.level_rects.append(text_rect.inflate(50, 30))
        screen.blit(text_surface, text_rect)

        hint = pygame.font.Font(font, 18).render(
            "Press ENTER or click Tutorial",
            True,
            black
        )

        screen.blit(
            hint,
            hint.get_rect(
                center=(screen_width // 2, 580)
            )
        )
