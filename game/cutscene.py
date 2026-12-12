
import pygame
from settings import screen_width, screen_height, font


class cutscene:
    def __init__(self, screen):
        self.screen = screen

        self.dialogue_font = pygame.font.Font(font, 25)
        self.prompt_font = pygame.font.Font(font, 18)

        self.dialogue = [
            "You are a stray cat living near a quiet village.",
            "A child used to stop and say hello on their way to school.",
            "But one day, the child stopped coming.",
            "You decide to follow the path and look for clues."
        ]

        self.dialogue_index = 0

        self.dialogue_box = pygame.Rect(
            35,
            screen_height - 175,
            screen_width - 70,
            140
        )

        self.dialogue_end = False

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                self.dialogue_index += 1

                if self.dialogue_index >= len(self.dialogue):
                    self.dialogue_end = True

    def draw(self):
        shade = pygame.Surface(
            (screen_width, screen_height),
            pygame.SRCALPHA
        )

        shade.fill((0, 0, 0, 100))
        self.screen.blit(shade, (0, 0))

        pygame.draw.rect(
            self.screen,
            (248, 235, 215),
            self.dialogue_box,
            border_radius=12
        )

        pygame.draw.rect(
            self.screen,
            (65, 48, 54),
            self.dialogue_box,
            3,
            border_radius=12
        )

        if not self.dialogue_end:
            text = self.dialogue_font.render(
                self.dialogue[self.dialogue_index],
                True,
                (45, 39, 48)
            )

            self.screen.blit(
                text,
                (60, self.dialogue_box.y + 35)
            )

            prompt = self.prompt_font.render(
                "SPACE / ENTER - Continue",
                True,
                (95, 75, 85)
            )

            prompt_rect = prompt.get_rect(
                bottomright=(
                    self.dialogue_box.right - 20,
                    self.dialogue_box.bottom - 12
                )
            )

            self.screen.blit(prompt, prompt_rect)
