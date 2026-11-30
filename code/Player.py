import pygame

from code.Const import PLAYER_FRAME, PLAYER_SPEED, WIN_WIDTH, PLAYER_HITBOX_SHRINK
from code.Entity import Entity


class Player(Entity):
    def __init__(self, name, position):
        super().__init__(name, position)

        frame_rect = pygame.Rect(0, 0, PLAYER_FRAME[0], PLAYER_FRAME[1])
        self.surf = self.surf.subsurface(frame_rect)
        self.rect = self.surf.get_rect(left=position[0], top=position[1])
        self.body = self.surf.get_bounding_rect()
        self.speed = PLAYER_SPEED

    def move(self):
            keys = pygame.key.get_pressed()

            if keys[pygame.K_LEFT]:
                self.rect.centerx -= self.speed

            if keys[pygame.K_RIGHT]:
                self.rect.centerx += self.speed

            if self.rect.left < 0:
                self.rect.left = 0

            if self.rect.right > WIN_WIDTH:
                self.rect.right = WIN_WIDTH

    def get_hitbox(self):
        hitbox = self.body.move(self.rect.left, self.rect.top)
        hitbox.inflate_ip(-PLAYER_HITBOX_SHRINK, -PLAYER_HITBOX_SHRINK)
        return hitbox