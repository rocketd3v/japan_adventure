
import pygame
import asyncio

pygame.init()

from settings import screen_width, screen_height, menu_background
from scenes.menu import menu
from scenes.help import help
from game.weather import leaves
from game.player import player
from scenes.level_select import level_select
from game.levels import level


screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Taiyaki")

background = pygame.image.load(menu_background).convert()
background = pygame.transform.scale(
    background, (screen_width, screen_height)
)

menu_screen = menu()
help_screen = help()
leaves_effect = leaves()
cat = player()
level_select_screen = level_select()
tutorial = level(screen)

clock = pygame.time.Clock()

run = True
current_scene = "menu"
menu_option = None


async def main():
    global run, current_scene, menu_option

    while run:
        dt = clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                if current_scene != "menu":
                    current_scene = "menu"
                    menu_option = None

            if current_scene == "menu":
                menu_option = menu_screen.menu_selection(event)
                mouse_option = menu_screen.mouse_selection(event)

                if mouse_option is not None:
                    menu_option = mouse_option

            elif current_scene == "level_select":
                keyboard_option = level_select_screen.keyboard_navigate(event)
                mouse_option = level_select_screen.mouse_select(event)

                if keyboard_option is not None:
                    tutorial.reset(cat)
                    current_scene = "game"

                elif mouse_option is not None:
                    tutorial.reset(cat)
                    current_scene = "game"

            elif current_scene == "game":
                tutorial.handle_event(event, cat)

            elif current_scene == "help":
                if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                    current_scene = "menu"

        if current_scene == "menu":
            screen.blit(background, (0, 0))
            menu_screen.draw_menu(screen)
            leaves_effect.update(screen)

            if menu_option == 0:
                current_scene = "level_select"
                menu_option = None

            elif menu_option == 1:
                current_scene = "help"
                menu_option = None

            elif menu_option == 2:
                menu_option = None

            elif menu_option == 3:
                run = False

        elif current_scene == "level_select":
            level_select_screen.draw(screen)

        elif current_scene == "game":
            tutorial.update(dt, cat)
            tutorial.draw_level(screen, cat)

        elif current_scene == "help":
            screen.blit(background, (0, 0))
            help_screen.draw_help(screen)

        pygame.display.flip()
        await asyncio.sleep(0)

    pygame.quit()


asyncio.run(main())
