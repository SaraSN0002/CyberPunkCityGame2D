import sys

import pygame

from code.EntityFactory import EntityFactory

class Level:
    def __init__(self, window, name):
        self.window = window
        self.name = name
        self.entity_list = []
        self.entity_list.extend(EntityFactory.get_entity(name + 'Bg'))

    def run(self):
        clock = pygame.time.Clock()

        while True:
            clock.tick(60)

            # DRAW ENTITIES
            for ent in self.entity_list:
                ent.move()
                ent.draw(self.window)

            pygame.display.flip()

            # CHECK EVENTS
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return