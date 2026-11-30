import random

import pygame

from code.Const import ENEMY_ANIM_FRAMES, ITEM_SIZE
from code.Const import ENEMY_ANIM_MS
from code.Const import ENEMY_CHIP_CHANCE
from code.Const import ENEMY_DROP_MAX
from code.Const import ENEMY_DROP_MIN
from code.Const import ENEMY_FRAME
from code.Const import ENEMY_SIZE
from code.Const import ENEMY_SPEED
from code.Const import ITEM_CHIP
from code.Const import ITEM_WRONG
from code.Const import WIN_WIDTH
from code.Entity import Entity


class Enemy(Entity):
    def __init__(self, name, position):
        super().__init__(name, position)

        # CUT EVERY FRAME OF THE SHEET AND SCALE IT
        self.frames = []

        for i in range(ENEMY_ANIM_FRAMES):
            frame_rect = pygame.Rect(i * ENEMY_FRAME[0], 0,
                                     ENEMY_FRAME[0], ENEMY_FRAME[1])
            frame = self.surf.subsurface(frame_rect)
            self.frames.append(pygame.transform.scale(frame, ENEMY_SIZE))

        self.frame_index = 0
        self.last_frame_time = pygame.time.get_ticks()
        self.surf = self.frames[0]
        self.rect = self.surf.get_rect(left=position[0], top=position[1])

        self.speed = ENEMY_SPEED
        self.direction = 1
        self.next_drop = self.get_next_drop_time()

    def get_next_drop_time(self):
        delay = random.randint(ENEMY_DROP_MIN, ENEMY_DROP_MAX)
        return pygame.time.get_ticks() + delay

    def animate(self):
        now = pygame.time.get_ticks()

        if now - self.last_frame_time >= ENEMY_ANIM_MS:
            self.last_frame_time = now
            self.frame_index += 1

            if self.frame_index >= len(self.frames):
                self.frame_index = 0

            self.surf = self.frames[self.frame_index]

    def move(self):
        self.animate()
        self.rect.centerx += self.speed * self.direction

        if self.rect.right >= WIN_WIDTH:
            self.direction = -1

        if self.rect.left <= 0:
            self.direction = 1

    def drop(self):
        """Return (item_name, item_position) when it is time, else None."""
        if pygame.time.get_ticks() < self.next_drop:
            return None

        self.next_drop = self.get_next_drop_time()

        if random.random() < ENEMY_CHIP_CHANCE:
            item_name = ITEM_CHIP
        else:
            item_name = ITEM_WRONG

        item_pos = (self.rect.centerx - ITEM_SIZE[0] // 2,
                    self.rect.bottom - 10)
        return item_name, item_pos