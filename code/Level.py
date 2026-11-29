import sys

import pygame

from code.Const import PLAYER_HEALTH, WIN_WIDTH, C_DARK, C_CYAN, GOAL_CHIPS, C_PINK
from code.EntityFactory import EntityFactory

class Level:
    def __init__(self, window, name):
        self.window = window
        self.name = name
        self.entity_list = []
        self.entity_list.extend(EntityFactory.get_entity(name + 'Bg'))

        self.chips = 0
        self.health = PLAYER_HEALTH

        self.hud_font = pygame.font.Font(
            './asset/PressStart2P-Regular.ttf', 10)
        self.hud_bar = pygame.Surface((WIN_WIDTH, 24))
        self.hud_bar.fill(C_DARK)
        self.hud_bar.set_alpha(170)

    def run(self):
        clock = pygame.time.Clock()

        while True:
            clock.tick(60)

            # DRAW ENTITIES
            for ent in self.entity_list:
                ent.move()
                ent.draw(self.window)

            # DRAW HUD
            self.draw_hud()

            pygame.display.flip()

            # CHECK EVENTS
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return

                    # TEMPORARY TEST KEYS (remove later)
                    if event.key == pygame.K_c:
                            self.chips += 1

                    if event.key == pygame.K_h:
                            self.health -= 1

    def draw_hud(self):
        self.window.blit(self.hud_bar, (0, 0))

        chips_text = 'CHIPS: ' + str(self.chips) + ' / ' + str(GOAL_CHIPS)
        self.level_text(chips_text, C_CYAN, (10, 12), 'left')

        health_text = 'HEALTH: ' + str(self.health)
        self.level_text(health_text, C_PINK, (WIN_WIDTH - 10, 12), 'right')

    def level_text(self, text, text_color, text_pos, align):
        text_surf = self.hud_font.render(text, True, text_color)

        if align == 'left':
            text_rect = text_surf.get_rect(midleft=text_pos)
        else:
            text_rect = text_surf.get_rect(midright=text_pos)

        self.window.blit(text_surf, text_rect)