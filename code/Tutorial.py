import sys

import pygame

from code.Const import WIN_WIDTH, WIN_HEIGHT, C_DARK, TUTORIAL_TITLE, C_CYAN, TUTORIAL_CATCH, C_RED, TUTORIAL_AVOID, \
    TUTORIAL_LINES, C_WHITE, C_PINK, TUTORIAL_SKIP, TUTORIAL_SECONDS


class Tutorial:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./asset/MenuBg.png').convert()
        self.rect = self.surf.get_rect(left=0, top=0)

        # DARK LAYER (covers the whole window)
        self.dark = pygame.Surface((WIN_WIDTH, WIN_HEIGHT))
        self.dark.fill(C_DARK)
        self.dark.set_alpha(200)

        # ICONS (scaled 2x, keeping the pixel art sharp)
        self.catch_icon = self.load_icon('Icon1')
        self.avoid_icon = self.load_icon('IconWrong2')

    def load_icon(self, name):
        icon = pygame.image.load('./asset/' + name + '.png').convert_alpha()
        return pygame.transform.scale(icon, (64, 64))

    def run(self):
        clock = pygame.time.Clock()
        start_time = pygame.time.get_ticks()

        while True:
            clock.tick(60)

            # COUNTDOWN
            elapsed = (pygame.time.get_ticks() - start_time) // 1000
            remaining = TUTORIAL_SECONDS - elapsed

            if remaining <= 0:
                return True

            # DRAW IMAGES
            self.window.blit(source=self.surf, dest=self.rect)
            self.window.blit(source=self.dark, dest=self.rect)

            catch_rect = self.catch_icon.get_rect(center=(170, 115))
            avoid_rect = self.avoid_icon.get_rect(center=(406, 115))
            self.window.blit(self.catch_icon, catch_rect)
            self.window.blit(self.avoid_icon, avoid_rect)

            # DRAW TEXTS
            self.tutorial_text(20, TUTORIAL_TITLE, C_CYAN,
                               ((WIN_WIDTH / 2), 35))
            self.tutorial_text(12, TUTORIAL_CATCH, C_CYAN, (170, 165))
            self.tutorial_text(12, TUTORIAL_AVOID, C_RED, (406, 165))

            for i in range(len(TUTORIAL_LINES)):
                self.tutorial_text(10, TUTORIAL_LINES[i], C_WHITE,
                                   ((WIN_WIDTH / 2), 210 + 24 * i))

            countdown_text = 'STARTING IN ' + str(remaining)
            self.tutorial_text(12, countdown_text, C_PINK,
                               ((WIN_WIDTH / 2), 290))
            self.tutorial_text(8, TUTORIAL_SKIP, C_WHITE,
                               ((WIN_WIDTH / 2), 310))

            pygame.display.flip()

            # CHECK EVENTS
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        return True

                    if event.key == pygame.K_ESCAPE:
                        return False

    def tutorial_text(self, text_size, text, text_color, text_center_pos):
        text_font = pygame.font.Font(
            './asset/PressStart2P-Regular.ttf', text_size)
        text_surf = text_font.render(text, True, text_color)
        text_rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(text_surf, text_rect)