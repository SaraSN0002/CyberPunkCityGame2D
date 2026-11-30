import random

import pygame

from code.Const import ITEM_KIND, ITEM_SPEED_MIN, ITEM_SPEED_MAX, WIN_HEIGHT, ITEM_SIZE
from code.Entity import Entity


class Item(Entity):
    def __init__(self, name, position):
        super().__init__(name, position)
        self.surf = pygame.transform.scale(self.surf, ITEM_SIZE)
        self.rect = self.surf.get_rect(left=position[0], top=position[1])

        self.kind = ITEM_KIND[name]
        self.pos_y = float(position[1])
        self.speed = random.uniform(ITEM_SPEED_MIN, ITEM_SPEED_MAX)

    def move(self):
        self.pos_y += self.speed
        self.rect.top = int(self.pos_y)

    def is_off_screen(self):
        return self.rect.top > WIN_HEIGHT