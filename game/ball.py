import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height, sounds=None):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])
        self.sounds = sounds or {}

    def move(self):
        self.x += self.velocity_x
        self.y += self.velocity_y

        # Bounce off top/bottom walls
        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            if "wall" in self.sounds:
                self.sounds["wall"].play()

    def check_collision(self, player, ai):
        # Player paddle collision
        if self.rect().colliderect(player.rect()):
            self.velocity_x = abs(self.velocity_x)
            self.x = player.x + player.width
            if "paddle" in self.sounds:
                self.sounds["paddle"].play()

        # AI paddle collision
        elif self.rect().colliderect(ai.rect()):
            self.velocity_x = -abs(self.velocity_x)
            self.x = ai.x - self.width
            if "paddle" in self.sounds:
                self.sounds["paddle"].play()

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])

        if "score" in self.sounds:
            self.sounds["score"].play()

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
        
