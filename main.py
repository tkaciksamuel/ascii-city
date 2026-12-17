import pygame

from renderer import AsciiRenderer

WINDOW_WIDTH = 1280
WINDOW_LENGTH = 720
FONT_SIZE = 16
FPS = 0


def main():
    pygame.init()

    screen = pygame.display.set_mode((WINDOW_WIDTH,WINDOW_LENGTH))
    pygame.display.set_caption("ASCII City")

    clock = pygame.time.Clock()
    renderer = AsciiRenderer(screen, FONT_SIZE)

    print(f"Grid resolution: {renderer.columns} x {renderer.rows}")

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((0,0,0))
        renderer.draw_grid()

        pygame.display.flip()
        clock.tick(FPS)

        pygame.display.set_caption(
            f"ASCII City | FPS: {clock.get_fps():.1f}"
        )

    pygame.quit()

if __name__ == "__main__":
    main()


