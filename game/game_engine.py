import pygame
from game.paddle import Paddle
from game.ball import Ball

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

class GameEngine:
    def __init__(self, width, height, winning_score=5):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100
        self.winning_score = winning_score

        # Load sounds
        pygame.mixer.init()
        self.sounds = {
            "paddle": pygame.mixer.Sound("sounds/paddle.wav"),
            "wall": pygame.mixer.Sound("sounds/wall.wav"),
            "score": pygame.mixer.Sound("sounds/score.wav")
        }

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height, self.sounds)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)
        self.game_over = False

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        if self.game_over:
            return

        self.ball.move()
        self.ball.check_collision(self.player, self.ai)

        # Scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.ball.reset()

        self.ai.auto_track(self.ball, self.height)
        self.check_game_over()

    def check_game_over(self):
        if self.player_score >= self.winning_score or self.ai_score >= self.winning_score:
            self.game_over = True

    def render(self, screen):
        screen.fill(BLACK)
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))

        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width // 4, 20))
        screen.blit(ai_text, (self.width * 3 // 4, 20))

        if self.game_over:
            winner = "Player Wins!" if self.player_score > self.ai_score else "AI Wins!"
            text = self.font.render(winner, True, WHITE)
            screen.blit(text, (self.width // 2 - text.get_width() // 2, self.height // 2 - 30))

            replay_text = self.font.render("Press 3, 5, or 7 to Replay | ESC to Quit", True, WHITE)
            screen.blit(replay_text, (self.width // 2 - replay_text.get_width() // 2, self.height // 2 + 30))

    def handle_replay_input(self, event):
        if not self.game_over:
            return None
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return "exit"
            elif event.key in (pygame.K_3, pygame.K_5, pygame.K_7):
                new_target = int(event.unicode)
                return new_target
        return None

    def reset_game(self, new_target):
        self.player_score = 0
        self.ai_score = 0
        self.winning_score = new_target
        self.game_over = False
        self.ball.reset()
