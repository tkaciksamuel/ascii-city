import pygame
import numpy as np

class AsciiRenderer:
    def __init__(self, screen: pygame.Surface, font_size: int):
        self.screen = screen
        self.font = pygame.font.SysFont("consolas", font_size)

        self.char_width, self.char_height = self.font.size("@")

        self.columns = self.screen.get_width() // self.char_width
        self.rows = self.screen.get_height() // self.char_height

        self.grid = np.full(
            (self.rows, self.columns),
            "@",
            dtype="<U1"
        )

        self.character_cache = {}

        self.positions = [
            (col * self.char_width, row * self.char_height)
            for row in range(self.rows)
            for col in range(self.columns)
        ]

    def get_character(self, character: str) -> pygame.Surface:
        if character not in self.character_cache:
            self.character_cache[character] = self.font.render(
                character, True, (0, 255, 0)
            )

        return self.character_cache[character]

    def draw_grid(self):
        draw_operations = [
            (self.get_character(character), position)
            for character, position in zip(
                self.grid.flat, self.positions
            )
        ]

        self.screen.blits(draw_operations, doreturn=False)
