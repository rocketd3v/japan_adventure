
import pygame
import os
from settings import screen_width


class player:
    def __init__(self):
        self.idle_image = pygame.image.load(
            "assets/player/idle.png"
        ).convert_alpha()

        self.idle_image = pygame.transform.scale_by(
            self.idle_image, 2
        )

        self.walking_images = []
        walking_folder = sorted(os.listdir("assets/player/walking"))

        for file in walking_folder:
            image = pygame.image.load(
                os.path.join("assets/player/walking", file)
            ).convert_alpha()

            image = pygame.transform.scale_by(image, 2)
            self.walking_images.append(image)

        self.width = self.idle_image.get_width()
        self.height = self.idle_image.get_height()

        self.x = 70
        self.y = 0

        self.speed = 5
        self.jump_strength = 13
        self.velocity_y = 0
        self.gravity = 0.5

        self.facing = "left"
        self.on_ground = False
        self.jump_requested = False

        self.image = self.idle_image
        self.animation_i = 0
        self.animation_timer = 0
        self.animation_speed = 180

    def rect(self):
        return pygame.Rect(
            round(self.x),
            round(self.y),
            self.width,
            self.height
        )

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (
                pygame.K_w,
                pygame.K_UP,
                pygame.K_SPACE
            ):
                self.jump_requested = True

    def reset(self, x, y):
        self.x = x
        self.y = y
        self.velocity_y = 0
        self.on_ground = False
        self.jump_requested = False
        self.animation_i = 0
        self.animation_timer = 0
        self.image = self.idle_image

    def movement(self, dt, platforms):
        frame_time = min(dt / 16.67, 2.5)

        keys = pygame.key.get_pressed()
        moving = False
        move_x = 0

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            move_x -= self.speed * frame_time
            self.facing = "left"
            moving = True

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            move_x += self.speed * frame_time
            self.facing = "right"
            moving = True

        # Horizontal movement
        previous_y = self.y
        self.x += move_x
        self.x = max(0, min(self.x, screen_width - self.width))

        player_rect = self.rect()

        for platform in platforms:
            vertical_overlap = (
                previous_y + self.height > platform.top + 4
                and previous_y < platform.bottom - 4
            )

            if vertical_overlap and player_rect.colliderect(platform):
                if move_x > 0:
                    self.x = platform.left - self.width
                elif move_x < 0:
                    self.x = platform.right

                player_rect = self.rect()

        # Jumping
        if self.jump_requested and self.on_ground:
            self.velocity_y = -self.jump_strength
            self.on_ground = False

        self.jump_requested = False

        # Vertical movement
        previous_top = self.y
        previous_bottom = self.y + self.height

        self.velocity_y += self.gravity * frame_time
        self.y += self.velocity_y * frame_time

        self.on_ground = False
        player_rect = self.rect()

        for platform in platforms:
            horizontal_overlap = (
                player_rect.right > platform.left
                and player_rect.left < platform.right
            )

            if not horizontal_overlap:
                continue

            # Landing on a platform
            if (
                self.velocity_y >= 0
                and previous_bottom <= platform.top
                and player_rect.bottom >= platform.top
            ):
                self.y = platform.top - self.height
                self.velocity_y = 0
                self.on_ground = True
                player_rect = self.rect()

            # Hitting the underside of a platform
            elif (
                self.velocity_y < 0
                and previous_top >= platform.bottom
                and player_rect.top <= platform.bottom
            ):
                self.y = platform.bottom
                self.velocity_y = 0
                player_rect = self.rect()

        # Screen boundaries
        if self.y < 0:
            self.y = 0
            self.velocity_y = 0

        # Walking animation
        if moving and self.walking_images:
            self.animation_timer += dt

            if self.animation_timer >= self.animation_speed:
                self.animation_i = (
                    self.animation_i + 1
                ) % len(self.walking_images)

                self.animation_timer -= self.animation_speed

            self.image = self.walking_images[self.animation_i]

        else:
            self.image = self.idle_image
            self.animation_i = 0
            self.animation_timer = 0

    def draw(self, screen):
        image = self.image

        if self.facing == "right":
            image = pygame.transform.flip(image, True, False)

        screen.blit(image, (round(self.x), round(self.y)))
