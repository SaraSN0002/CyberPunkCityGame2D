import sys

import pygame

from code.Const import PLAYER_HEALTH, WIN_WIDTH, C_DARK, C_CYAN, GOAL_CHIPS, C_PINK, MAX_ITEMS_ON_SCREEN
from code.Enemy import Enemy
from code.EntityFactory import EntityFactory
from code.Item import Item


class Level:
    def __init__(self, window, name):
        self.window = window
        self.name = name
        self.entity_list = []
        self.entity_list.extend(EntityFactory.get_entity(name + 'Bg'))
        self.player = EntityFactory.get_entity('Player1')[0]
        self.entity_list.append(self.player)
        self.entity_list.extend(EntityFactory.get_entity('Enemy1'))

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

            can_drop = self.count_items() < MAX_ITEMS_ON_SCREEN
            new_entities = []

            # UPDATE AND DRAW ENTITIES
            for ent in self.entity_list:
                ent.move()
                ent.draw(self.window)

                if isinstance(ent, Enemy) and can_drop:
                    drop = ent.drop()

                    if drop is not None:
                        item_list = EntityFactory.get_entity(
                            drop[0], drop[1])
                        new_entities.extend(item_list)

            self.entity_list.extend(new_entities)

            # REMOVE ITEMS THAT LEFT THE SCREEN
            for item in list(self.entity_list):
                if isinstance(item, Item):
                    if item.is_off_screen():
                        self.entity_list.remove(item)
            # CHECK COLLISIONS
            self.check_collisions()

            # DRAW HUD
            self.draw_hud()

            pygame.display.flip()

            # CHECK END CONDITIONS
            if self.health <= 0:
                return 'lose'

            if self.chips >= GOAL_CHIPS:
                return 'win'

            # CHECK EVENTS
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return None

    def count_items(self):
        count = 0

        for ent in self.entity_list:
            if isinstance(ent, Item):
                count += 1

        return count

    def check_collisions(self):
        hitbox = self.player.get_hitbox()

        for item in list(self.entity_list):
            if isinstance(item, Item):
                if hitbox.colliderect(item.rect):
                    if item.kind == 'chip':
                        self.chips += 1
                    elif item.kind == 'wrong':
                        self.health -= 1

                    self.entity_list.remove(item)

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
