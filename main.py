import pygame
import sys
from game.cameragroup import CameraGroup

class GameState:

    deltatime = 0


class GameConstants:
    
    backgroundcolor = (64, 55, 41)


class Game:
    def __init__(self):
        pygame.init()
        self.current_window_size = (1920, 1080)
        self.fullscreen = True
        self.window = pygame.display.set_mode(self.current_window_size, vsync=1)
        if self.fullscreen:
            pygame.display.toggle_fullscreen()

        self.clock = pygame.time.Clock()
        self.gamesurf = pygame.Surface((640, 360), pygame.SRCALPHA).convert_alpha()

        self.done = False
        self.cameragroup = CameraGroup()

    def handle_event(self, e):
        if e.type == pygame.QUIT:
            self.done = True
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_ESCAPE:
                self.done = True

    def draw(self):
        pass

    def run(self):

        self.dt = self.clock.tick() / 1000
        while not self.done:
            self.dt = self.clock.tick() / 1000

            for event in pygame.event.get():

                self.handle_event(event)

            self.window.fill(GameConstants.backgroundcolor)
            self.gamesurf.fill((0, 0, 0, 0))

            self.draw()

            gamesurf_mask = pygame.mask.from_surface(self.gamesurf)

            outline = gamesurf_mask.to_surface(
                setcolor=(176, 176, 176, 255), unsetcolor=(0, 0, 0, 0)
            )

            gamesurf_overlay = self.gamesurf.copy()

            self.gamesurf.fill((0, 0, 0, 0))

            self.gamesurf.blit(outline, (1, 0))
            self.gamesurf.blit(outline, (-1, 0))
            self.gamesurf.blit(outline, (0, 1))
            self.gamesurf.blit(outline, (0, -1))

            self.gamesurf.blit(gamesurf_overlay, (0, 0))

            scaled_gamesurf = pygame.transform.scale(
                self.gamesurf, self.current_window_size
            )

            self.window.blit(
                scaled_gamesurf,
                scaled_gamesurf.get_rect(
                    center=(
                        self.current_window_size[0] / 2,
                        self.current_window_size[1] / 2,
                    )
                ),
            )

            pygame.display.flip()


if __name__ == "__main__":
    game = Game()
    game.run()
    pygame.quit()
    sys.exit()
