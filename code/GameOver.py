import sys

import pygame

from code.Const import C_CYAN
from code.Const import C_DARK
from code.Const import C_DARK_RED
from code.Const import C_RED
from code.Const import C_WHITE
from code.Const import END_BACK
from code.Const import END_LOSE_SUB
from code.Const import END_LOSE_TITLE
from code.Const import END_WIN_SUB
from code.Const import END_WIN_TITLE
from code.Const import WIN_HEIGHT
from code.Const import WIN_WIDTH


class GameOver:
    def __init__(self, window, won):
        self.window = window
        self.won = won

        # KEEP THE LAST FRAME OF THE LEVEL AS BACKGROUND
        self.snapshot = window.copy()

        if won:
            self.title = END_WIN_TITLE
            self.sub = END_WIN_SUB
            self.title_color = C_CYAN
            layer_color = C_DARK
        else:
            self.title = END_LOSE_TITLE
            self.sub = END_LOSE_SUB
            self.title_color = C_RED
            layer_color = C_DARK_RED

        # DARK LAYER (covers the whole window)
        self.dark = pygame.Surface((WIN_WIDTH, WIN_HEIGHT))
        self.dark.fill(layer_color)
        self.dark.set_alpha(190)

    def run(self):
        clock = pygame.time.Clock()

        while True:
            clock.tick(60)

            # DRAW IMAGES
            self.window.blit(self.snapshot, (0, 0))
            self.window.blit(self.dark, (0, 0))

            # DRAW TEXTS
            self.end_text(24, self.title, self.title_color,
                          ((WIN_WIDTH / 2), 130))
            self.end_text(12, self.sub, C_WHITE,
                          ((WIN_WIDTH / 2), 180))
            self.end_text(8, END_BACK, C_WHITE,
                          ((WIN_WIDTH / 2), 270))

            pygame.display.flip()

            # CHECK EVENTS
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        return

                    if event.key == pygame.K_ESCAPE:
                        return

    def end_text(self, text_size, text, text_color, text_center_pos):
        text_font = pygame.font.Font(
            './asset/PressStart2P-Regular.ttf', text_size)
        text_surf = text_font.render(text, True, text_color)
        text_rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(text_surf, text_rect)