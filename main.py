import pygame
from game.game_engine import GameEngine

pygame.init()
pygame.font.init()

WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

clock = pygame.time.Clock()
FPS = 60

def main():
    engine = GameEngine(WIDTH, HEIGHT)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            choice = engine.handle_replay_input(event)
            if choice == "exit":
                running = False
            elif isinstance(choice, int):
                engine.reset_game(choice)

        engine.handle_input()
        engine.update()
        engine.render(SCREEN)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
